# Bir Varmış — Masal Atlası

Türk halk masallarını bir galaksi haritası üzerinde yıldızlar olarak sunan etkileşimli dijital masal arşivi. **Programlamaya Giriş** dersi için vizede başlatılan proje, final için metin analizi ve API entegrasyonuyla genişletildi.

**Hazırlayan:** İdil Özgül – 86240056 · **Ders:** Programlamaya Giriş · **Öğretim Üyesi:** Meral Şentürk

🔗 **Canlı site:** https://ozgulidil4-lgtm.github.io/bir-varmis-masal-atlasi-final/

🎬 **Final sunum videosu:** https://youtu.be/LnmDzkf4O-o

📄 **Final raporu:** [86240056-İdilÖzgül-ProgramlamayaGiriş-GüzFinal.pdf](86240056-İdilÖzgül-ProgramlamayaGiriş-GüzFinal.pdf)

---

## Final projesinde neler var?

### 1. Web sitesi (`index.html` + `style.css` + `script.js`)
- **Galaksi haritası:** 10 masal, haritada farklı boyutlarda gezegen/yıldız olarak yer alır.
- **Kütüphanem:** Masalları arama, kategoriye göre süzme, okuma ekranı, yazı boyutu ayarı, önceki/sonraki masala geçiş.
- **Masalların Kelime Evreni:** Colab analizinin sonuçları (sık kelimeler, kelime çiftleri, TF-IDF anahtar kelimeleri, duygu eğilimi, uzunluk karşılaştırması) sitede görselleştirilir.
- **Masalların Karakter Evreni:** 12. hafta Colab çalışmasının sonuçları (`masal_karakter_evreni.json`): figürlü kahraman kartları, masalların hayvanları, duygu bahçesi ve aynı cümlede geçen karakterleri gösteren etkileşimli karakter ağı.
- **Kültür Keşfi:** Wikipedia API ile masallardaki kavramlar hakkında canlı arama.
- **Masal Keşif Atölyesi, Masal Not Defterim, Kelime Merceği:** Okuru masalla etkileşime sokan mini etkinlikler.
- Mobil uyumlu tasarım.

### 2. Metin analizi (`masal_atlasi_10_masal_ve_genel_tam_analiz.ipynb`)
Google Colab'da Python ile hazırlanan defter, sitedeki 10 masalı hem tek tek hem de birleşik metin olarak inceler:

| Bölüm | Yöntem |
|---|---|
| Tokenization | Türkçe metni kelimelere ayırma, durak kelimeleri çıkarma |
| Unigram | En sık geçen kelimeler |
| Bigram | Art arda gelen anlamlı kelime çiftleri |
| TF-IDF | Her masala özgü ayırt edici kelimeler |
| Duygu eğilimi | Basit sözlük tabanlı olumlu/olumsuz sayımı |
| Uzunluk | Masalların kelime sayısı karşılaştırması |
| Kelime bulutu | 10 masal + 1 genel, toplam 11 bulut |

Kullanılan kütüphaneler: `pandas`, `matplotlib`, `scikit-learn`, `wordcloud`.

**Öne çıkan sonuçlar (10 masal birlikte):** 4.536 kelime, 1.966 farklı anlamlı kelime, masal başına ortalama ~454 kelime. En sık kelimeler *adam, padişah, keloğlan, genç*; en sık kelime çiftleri *kaplan adam* ve *peri kızı*. Genel duygu eğilimi **olumlu**.

### 3. Analiz sonuçları (`masal_analiz_sonuclari.json`)
Colab defterinin son hücresi sonuçları bu dosyaya yazar. Sitedeki **Masalların Kelime Evreni** bölümü bu sonuçlardan beslenir; analiz tarayıcıda yeniden hesaplanmaz.

---

## Final gereksinim kontrolü
- [x] **Web sayfası:** Vize sitesi geliştirildi (galaksi haritası, Kütüphanem, Kelime Evreni, Karakter Evreni, Kültür Keşfi, Keşif Atölyesi, Not Defterim, Kelime Merceği)
- [x] **Google Colab ile metin analizi:** Sitedeki 10 masal; tokenization, stop word temizliği, kelime sıklığı (unigram, bigram), anahtar kelime çıkarımı (TF-IDF), metinler arası karşılaştırma (uzunluk, duygu, anahtar kelimeler)
- [x] **Görselleştirme:** Grafikler, 11 kelime bulutu, Masal Gökyüzü, kahramanlar, hayvanlar, duygu bahçesi, karakter ağı; sonuçlar yorumlandı
- [x] **API entegrasyonu:** Wikipedia REST API ile Kültür Keşfi ve okuma ekranındaki kültür izleri
- [x] **Tasarım bütünlüğü:** Analiz ve API sonuçları sitenin kendi bölümlerinde, aynı tema ve renklerle
- [x] **Harici CSS ve JS:** `style.css` ve `script.js` ayrı dosyalarda; HTML'de satır içi JavaScript yok
- [x] **Kalite testi:** Playwright E2E, 19/19 test başarılı
- [x] **Video sunumu:** https://youtu.be/LnmDzkf4O-o
- [x] **Teslim belgesi:** Ad soyad, proje adı, GitHub ve video bağlantılarını içeren [final raporu (PDF)](86240056-İdilÖzgül-ProgramlamayaGiriş-GüzFinal.pdf)
- [x] **Haftalık çalışmalar ve ödevler:** [`haftalik-calismalar/`](haftalik-calismalar/), [`odev-1-external-css-js/`](odev-1-external-css-js/), [`odev-2-svg-manipulasyonu/`](odev-2-svg-manipulasyonu/)

## Masallar
Keloğlan ve Altın Bülbül · Üç Turunçlar · Kırkıncı Oda · Nardaniye Hanım · Tuz Kadar Sevgi · Peri Kızı · Ali Cengiz Oyunu · Keloğlan ile Yılan, Köpek, Kedi ve Balık · Kırk Dost Masalı · Değirmenci ile Tilki

**Kaynak:** T.C. Kültür ve Turizm Bakanlığı e-kitap arşivi.

## Dosyalar
```
index.html                                        → Sayfanın HTML yapısı ve içeriği
style.css                                         → Harici CSS: renkler, galaksi haritası, yerleşim, mobil uyum
script.js                                         → Harici JavaScript: masal verisi ve tüm etkileşimler, Wikipedia API
masal_atlasi_10_masal_ve_genel_tam_analiz.ipynb   → Colab metin analizi
masal_analiz_sonuclari.json                       → Analiz sonuçları
masal_karakter_evreni.json                        → 12. hafta karakter, hayvan, duygu ve karakter ağı sonuçları
86240056-İdilÖzgül-ProgramlamayaGiriş-GüzFinal.pdf → Final raporu
odev-1-external-css-js/                           → 1. ödev: External CSS ve JS ile yapılandırma
odev-2-svg-manipulasyonu/                         → 2. ödev: SVG kod manipülasyonu (RAWGraphs önce/sonra)
haftalik-calismalar/                              → Vize sonrası (8. haftadan itibaren) çalışmaların ekran görüntüleri
```

## Ödevler
Dönem içindeki iki ödev, birbirine karışmasın diye ayrı klasörlerde durur. Her klasörün kendi README dosyası vardır.

| Ödev | Klasör | Canlı sayfa |
|---|---|---|
| 1. External CSS ve JS ile Projenizi Yapılandırma | [`odev-1-external-css-js/`](odev-1-external-css-js/) | https://ozgulidil4-lgtm.github.io/bir-varmis-masal-atlasi-final/odev-1-external-css-js/index.html |
| 2. SVG Kod Manipülasyonu (RAWGraphs önce/sonra) | [`odev-2-svg-manipulasyonu/`](odev-2-svg-manipulasyonu/) | https://ozgulidil4-lgtm.github.io/bir-varmis-masal-atlasi-final/odev-2-svg-manipulasyonu/index.html |

## Haftalık çalışmalar
Vize sonrasındaki ders içi uygulamalar ve ödevlerin ekran görüntüleri [`haftalik-calismalar/`](haftalik-calismalar/) klasöründedir. Vize öncesi 1–6. haftalar vize deposundadır.

| Klasör | Çalışma |
|---|---|
| `hafta-8/` | Diziden Renkleri Kutulara Ver (CodePen): renk dizisi, `for` döngüsü ve `createElement` ile kutu oluşturma, `addEventListener` |
| `hafta-9/` | Canvas ile üretken çizim (CodePen): rastgele yarım daireler, `fillText` ile kelimeler, `translate` / `rotate` ile döndürme |
| `hafta-11/` | Space Explorer (CodePen): NASA API'lerinden görsel çekme ve arama · Haber verisi analizi (Colab): Google News RSS, `pandas`, kaynak ve tarih grafikleri, kelime bulutu |
| `hafta-12/` | 12. hafta: Colab'da tokenization, stop word ve gürültü temizliği, temizlenmiş metnin txt olarak kaydı, "Masal Gökyüzü", "Masalların Kahramanları", "Masalların Hayvanları" ve "Masalların Duygu Bahçesi" görselleri, sistem mimarisi ve kullanıcı akışı şemaları · Playwright ile 19 senaryoluk E2E kalite testi (`e2e_test.py`, test raporu) |
| `odev-1-external-css-js/` | 1. ödevin ekran görüntüleri |
| `odev-2-svg-manipulasyonu/` | 2. ödevin ekran görüntüleri |

## Harici CSS ve JS yapısı
Vizede tek bir `index.html` dosyası olan site, **HTML, CSS ve JavaScript olmak üzere üç ayrı dosyaya** ayrıldı.

- `index.html` içinde iç `<style>` ya da iç `<script>` bloğu yoktur.
- Stil dosyası `<head>` içinde `<link rel="stylesheet" href="style.css">` ile bağlanır.
- Betik dosyası `</body>` kapanmadan hemen önce `<script src="script.js"></script>` ile bağlanır. Böylece betik çalıştığında sayfadaki bütün öğeler yüklenmiş olur.
- Sayfadaki 12 stil bloğu `style.css` içinde, 4 betik bloğu `script.js` içinde aynı sırayla ve yorum satırlarıyla ayrılmış bölümler hâlinde durur. Sıra korunduğu için sonraki kurallar öncekileri yine aynı şekilde geçersiz kılar.
- HTML'deki `onclick`, `oninput` ve `onkeydown` nitelikleri de kaldırıldı. Düğmeler yalnızca `data-*` nitelikleriyle işaretlenir (örneğin `data-filtre="Macera"`, `data-yazi="2"`); hangi fonksiyonun çalışacağına `script.js` sonundaki `addEventListener` kodları karar verir. Böylece `index.html` içinde hiç JavaScript kodu kalmaz.

## Çalıştırma
1. Depoyu indirin ya da klonlayın.
2. `index.html`, `style.css` ve `script.js` dosyalarını **aynı klasörde** tutun. (Analiz sonuçları `script.js` içine aktarıldığı için site çalışırken JSON dosyasını okumaz.)
3. `index.html` dosyasını tarayıcıda açın. Kurulum gerekmez; yalnızca **Kültür Keşfi** (Wikipedia API) bölümü için internet bağlantısı gerekir.

## Vize sürümü
Vizede teslim edilen ilk sürüm ayrı bir depoda: https://github.com/ozgulidil4-lgtm/bir-varmis-masal-atlasi

🎬 **Vize sunum videosu:** https://www.youtube.com/watch?v=S6DHLm4jcbs

## Teknolojiler
HTML · CSS · JavaScript · Wikipedia REST API · Python (Google Colab)

---
İdil Özgül · 86240056 · Programlamaya Giriş
