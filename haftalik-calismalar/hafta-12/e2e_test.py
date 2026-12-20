"""
Bir Varmış – Masal Atlası | Playwright E2E (uçtan uca) kalite testi
Programlamaya Giriş · 12. hafta ders içi çalışma · İdil Özgül – 86240056

Kullanım:
    pip install playwright && playwright install chromium
    python e2e_test.py                      # canlı siteyi test eder
    python e2e_test.py index.html           # bilgisayardaki dosyayı test eder

Her test sitenin bir özelliğini gerçek bir tarayıcıda (Chromium) kullanıcı gibi dener:
tıklar, yazar, sayfayı yeniler ve sonucun beklenen gibi olup olmadığını kontrol eder.
Sonuçlar ekrana ve e2e_sonuclar.txt dosyasına yazılır, ekran görüntüleri kaydedilir.
"""
import sys
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

CANLI_SITE = "https://ozgulidil4-lgtm.github.io/bir-varmis-masal-atlasi-final/"
hedef = sys.argv[1] if len(sys.argv) > 1 else CANLI_SITE
hedef_adi = hedef
if not hedef.startswith("http"):
    hedef = Path(hedef).resolve().as_uri()

sonuclar = []          # (no, test adı, durum, ayrıntı)
GORSEL = Path("e2e_ekran_goruntuleri")
GORSEL.mkdir(exist_ok=True)


def test(ad):
    """Bir fonksiyonu test olarak kaydeder; hata çıkarsa testi BAŞARISIZ sayar."""
    def sarici(fonksiyon):
        def calistir(sayfa):
            no = len(sonuclar) + 1
            try:
                ayrinti = fonksiyon(sayfa)
                durum = "BAŞARILI"
            except AtlaHatasi as h:
                durum, ayrinti = "ATLANDI", str(h)
            except Exception as h:
                durum, ayrinti = "BAŞARISIZ", str(h).splitlines()[0][:160]
            sonuclar.append((no, ad, durum, ayrinti or ""))
            print(f"[{no:02d}] {durum:<10} {ad} — {ayrinti}")
        return calistir
    return sarici


class AtlaHatasi(Exception):
    pass


def kontrol(kosul, mesaj):
    if not kosul:
        raise AssertionError(mesaj)


def sayfayi_ac(sayfa):
    sayfa.goto(hedef)
    sayfa.wait_for_selector("#masalAlani .masal")


# ---------------------------------------------------------------- testler
@test("Sayfa yükleniyor ve başlık doğru")
def t_yukleme(sayfa):
    t0 = time.time()
    sayfayi_ac(sayfa)
    sure = int((time.time() - t0) * 1000)
    kontrol("Masal Atlası" in sayfa.title(), "Sayfa başlığı beklenen gibi değil")
    sayfa.screenshot(path=GORSEL / "01_ana_sayfa.png")
    return f"{sure} ms içinde yüklendi, başlık: {sayfa.title()}"


@test("Harici CSS ve JS bağlı, HTML'de satır içi JavaScript yok")
def t_harici(sayfa):
    css = sayfa.locator('link[rel="stylesheet"][href^="style.css"]').count()
    js = sayfa.locator('script[src^="script.js"]').count()
    ic_stil = sayfa.locator("style").count()
    ic_betik = sayfa.locator("script:not([src])").count()
    kontrol(css == 1 and js == 1, "style.css veya script.js bağlı değil")
    kontrol(ic_stil == 0 and ic_betik == 0, "Sayfada iç <style> ya da <script> bloğu var")
    return f"style.css ve script.js bağlı; iç <style>: {ic_stil}, iç <script>: {ic_betik}"


@test("Atlasta 10 masal gösteriliyor")
def t_masal_sayisi(sayfa):
    adet = sayfa.locator("#masalAlani .masal").count()
    kontrol(adet == 10, f"10 yerine {adet} masal var")
    return f"{adet} masal yıldızı bulundu"


@test("Arama kutusu masalları süzüyor")
def t_arama(sayfa):
    sayfa.fill("#arama", "keloğlan")
    adet = sayfa.locator("#masalAlani .masal").count()
    kontrol(adet == 2, f"'keloğlan' araması 2 yerine {adet} sonuç verdi")
    sayfa.fill("#arama", "zzzz")
    bos = sayfa.locator("#bosMesaj").is_visible()
    kontrol(bos, "Sonuç yokken boş mesajı görünmedi")
    sayfa.fill("#arama", "")
    return "'keloğlan' → 2 masal; anlamsız aramada 'sonuç yok' mesajı görünüyor"


@test("Kategori filtresi çalışıyor")
def t_filtre(sayfa):
    sayfa.click('[data-filtre="Büyülü"]')
    adet = sayfa.locator("#masalAlani .masal").count()
    kontrol(adet == 3, f"'Büyülü' filtresi 3 yerine {adet} masal gösterdi")
    sayfa.click('[data-filtre="Hepsi"]')
    kontrol(sayfa.locator("#masalAlani .masal").count() == 10, "'Tümü' 10 masalı geri getirmedi")
    return "Büyülü → 3 masal, Tümü → 10 masal"


@test("Masal önizleme ve okuma ekranı açılıyor")
def t_okuma(sayfa):
    sayfa.locator("#masalAlani .masal").nth(2).click()
    sayfa.wait_for_selector("#masalOnizleme", state="visible")
    sayfa.click('[data-islem="onizlemedenOku"]')
    sayfa.wait_for_selector("#okuma", state="visible")
    baslik = sayfa.inner_text("#okumaBaslik")
    kontrol(baslik == "Kırkıncı Oda", f"Beklenen masal açılmadı: {baslik}")
    kontrol(len(sayfa.inner_text("#masalMetni")) > 1000, "Masal metni boş görünüyor")
    sayfa.screenshot(path=GORSEL / "02_okuma_ekrani.png")
    return f"'{baslik}' açıldı, metin gösteriliyor"


@test("Yazı boyutu düğmeleri ve 14–28 px sınırları")
def t_yazi(sayfa):
    for _ in range(10):
        sayfa.click('[data-yazi="2"]')
    ust = sayfa.eval_on_selector("#masalMetni", "e => e.style.fontSize")
    for _ in range(12):
        sayfa.click('[data-yazi="-2"]')
    alt = sayfa.eval_on_selector("#masalMetni", "e => e.style.fontSize")
    kontrol(ust == "28px" and alt == "14px", f"Sınırlar hatalı: üst {ust}, alt {alt}")
    sayfa.click('[data-yazi="2"]'); sayfa.click('[data-yazi="2"]')
    return f"Üst sınır {ust}, alt sınır {alt}"


@test("Sonraki ve önceki masala geçiş")
def t_gecis(sayfa):
    once = sayfa.inner_text("#okumaBaslik")
    sayfa.click('[data-yon="1"]')
    sonra = sayfa.inner_text("#okumaBaslik")
    sayfa.click('[data-yon="-1"]')
    geri = sayfa.inner_text("#okumaBaslik")
    kontrol(sonra != once and geri == once, "Masallar arası geçiş beklenen gibi değil")
    return f"{once} → {sonra} → {geri}"


@test("Mini test (quiz) soru ve cevaplarla çalışıyor")
def t_quiz(sayfa):
    secenekler = sayfa.locator("#quizSecenekler button")
    kontrol(secenekler.count() >= 2, "Quiz seçenekleri bulunamadı")
    secenekler.first.click()
    geri_bildirim = sayfa.inner_text("#quizGeribildirim").strip()
    kontrol(geri_bildirim != "", "Cevaptan sonra geri bildirim gösterilmedi")
    return f"{secenekler.count()} seçenek; cevap sonrası geri bildirim: “{geri_bildirim[:40]}”"


@test("Favori ve okundu işaretleri sayfa yenilense de kalıyor (localStorage)")
def t_favori(sayfa):
    sayfa.click("#okumaFavori")
    sayfa.click("#okumaOkundu")
    sayfa.reload()
    sayfa.wait_for_selector("#masalAlani .masal")
    favori = sayfa.inner_text("#favoriSayi").strip()
    okunan = sayfa.inner_text("#okunanSayi").strip()
    kontrol(favori == "1" and okunan == "1", f"Kayıt kalıcı değil (favori {favori}, okunan {okunan})")
    sayfa.locator("#kutuphanem").scroll_into_view_if_needed()
    sayfa.screenshot(path=GORSEL / "03_kutuphane.png")
    return "Yenilemeden sonra favori: 1, okunan: 1"


@test("Not defterine not kaydediliyor")
def t_not(sayfa):
    sayfa.select_option("#notMasalSec", index=1)
    sayfa.fill("#notMetni", "E2E test notu")
    sayfa.click('[data-islem="notKaydet"]')
    kontrol("E2E test notu" in sayfa.inner_text("#notListesi"), "Not listede görünmedi")
    return "Not kaydedildi ve listede görünüyor"


@test("Kelime Merceği kelimenin geçtiği masalları buluyor")
def t_mercek(sayfa):
    sayfa.fill("#mercekKelime", "padişah")
    sayfa.click('[data-islem="kelimeMercegiAra"]')
    metin = sayfa.inner_text("#mercekSonuc")
    kontrol("Keloğlan" in metin or "masal" in metin.lower(), "Mercek sonucu boş")
    return "‘padişah’ için sonuç listelendi"


@test("Colab analiz sonuçları sitede doğru gösteriliyor")
def t_analiz(sayfa):
    ozet = sayfa.inner_text("#analizOzet")
    kontrol("4.536" in ozet and "1.966" in ozet and "Kırkıncı Oda" in ozet,
            "Özet sayılar Colab sonuçlarıyla uyuşmuyor")
    sayfa.locator("#analiz").scroll_into_view_if_needed()
    sayfa.screenshot(path=GORSEL / "04_analiz.png")
    return "4.536 token, 1.966 farklı kelime, en uzun masal Kırkıncı Oda"


@test("Karakter Evreni: kahramanlar, hayvanlar, duygu bahçesi ve karakter ağı")
def t_karakter_evreni(sayfa):
    kahraman = sayfa.locator("#kahramanKartlari .kahraman").count()
    hayvan = sayfa.locator("#hayvanSirasi .hayvan").count()
    cicek = sayfa.locator("#duyguBahcesi .cicek").count()
    dugum = sayfa.locator("#karakterAgi .dugum").count()
    kontrol((kahraman, hayvan, cicek, dugum) == (16, 12, 10, 16),
            f"Beklenmeyen sayılar: {kahraman} kahraman, {hayvan} hayvan, {cicek} çiçek, {dugum} düğüm")
    sayfa.locator('#karakterAgi .dugum[data-karakter="Kız"]').hover()
    bilgi = sayfa.inner_text("#agBilgi")
    kontrol("Peri (14)" in bilgi, "Karakter ağında üzerine gelince bağlar gösterilmedi")
    sayfa.locator("#karakter-evreni").scroll_into_view_if_needed()
    sayfa.screenshot(path=GORSEL / "05_karakter_evreni.png")
    return "16 kahraman, 12 hayvan, 10 çiçek, 16 düğümlü ağ; ‘Kız’ → Peri (14), Padişah (10)…"


@test("Kültür Keşfi: Wikipedia REST API ile canlı arama")
def t_api(sayfa):
    sayfa.fill("#apiArama", "Keloğlan")
    sayfa.click('[data-islem="kulturAra"]')
    try:
        sayfa.wait_for_selector("#apiSonuc .api-sonuc", timeout=8000)
    except Exception:
        if "yanıt" in sayfa.inner_text("#apiSonuc") or "bağlan" in sayfa.inner_text("#apiSonuc").lower():
            raise AtlaHatasi("Bu ortamda internete erişim yok; hata mesajı doğru gösterildi")
        raise
    adet = sayfa.locator("#apiSonuc .api-sonuc").count()
    sayfa.locator("#kultur").scroll_into_view_if_needed()
    sayfa.screenshot(path=GORSEL / "07_kultur_kesfi.png")
    return f"{adet} sonuç geldi; {sayfa.inner_text('#apiIstek')[:70]}"


def tasma_testi(genislik, yukseklik, ad, dosya_adi):
    @test(f"Cihaz uyumluluğu – {ad} ({genislik}×{yukseklik}): yatay taşma yok")
    def t(sayfa):
        sayfa.set_viewport_size({"width": genislik, "height": yukseklik})
        sayfayi_ac(sayfa)
        tasma = sayfa.evaluate("document.documentElement.scrollWidth - window.innerWidth")
        kontrol(tasma <= 0, f"Sayfa {tasma}px yana taşıyor")
        sayfa.screenshot(path=GORSEL / f"06_{dosya_adi}.png")
        return f"scrollWidth taşması: {max(tasma, 0)} px"
    return t


# ---------------------------------------------------------------- çalıştır
with sync_playwright() as p:
    tarayici = p.chromium.launch()
    sayfa = tarayici.new_page(viewport={"width": 1280, "height": 800})
    konsol_hatalari = []
    sayfa.on("pageerror", lambda h: konsol_hatalari.append(str(h)))
    sayfa.on("dialog", lambda d: d.dismiss())

    for t in [t_yukleme, t_harici, t_masal_sayisi, t_arama, t_filtre, t_okuma, t_yazi,
              t_gecis, t_quiz, t_favori, t_not, t_mercek, t_analiz, t_karakter_evreni, t_api]:
        t(sayfa)
    for g, y, ad, dosya in [(390, 844, "Telefon", "telefon"), (768, 1024, "Tablet", "tablet"),
                           (1440, 900, "Masaüstü", "masaustu")]:
        tasma_testi(g, y, ad, dosya)(sayfa)

    @test("Tarayıcı konsolunda JavaScript hatası yok")
    def t_konsol(sayfa):
        kontrol(not konsol_hatalari, f"{len(konsol_hatalari)} hata: {konsol_hatalari[:1]}")
        return "Test boyunca hiç JavaScript hatası oluşmadı"
    t_konsol(sayfa)
    tarayici.close()

basarili = sum(1 for s in sonuclar if s[2] == "BAŞARILI")
atlanan = sum(1 for s in sonuclar if s[2] == "ATLANDI")
ozet = f"\nToplam {len(sonuclar)} test · {basarili} başarılı · {atlanan} atlandı · " \
       f"{len(sonuclar) - basarili - atlanan} başarısız"
print(ozet)
with open("e2e_sonuclar.txt", "w", encoding="utf-8") as dosya:
    dosya.write(f"Bir Varmış – Masal Atlası | Playwright E2E test sonuçları\nHedef: {hedef_adi}\n"
                f"Tarih: {time.strftime('%d.%m.%Y %H:%M')}\n\n")
    for no, ad, durum, ayrinti in sonuclar:
        dosya.write(f"[{no:02d}] {durum:<10} {ad}\n      {ayrinti}\n")
    dosya.write(ozet + "\n")
