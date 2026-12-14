# Bir Varmış — Masal Atlası

Türk halk masallarını bir galaksi haritası üzerinde yıldızlar olarak sunan etkileşimli dijital masal arşivi. **Programlamaya Giriş** dersi için vizede başlatılan proje, final için metin analizi ve API entegrasyonuyla genişletildi.

🔗 **Canlı site:** https://ozgulidil4-lgtm.github.io/bir-varmis-masal-atlasi-final/

---

## Final projesinde neler var?

### 1. Web sitesi (`index.html` + `style.css` + `script.js`)
- **Galaksi haritası:** 10 masal, haritada farklı boyutlarda gezegen/yıldız olarak yer alır.
- **Kütüphanem:** Masalları arama, kategoriye göre süzme, okuma ekranı, yazı boyutu ayarı, önceki/sonraki masala geçiş.
- **Masalların Kelime Evreni:** Colab analizinin sonuçları (sık kelimeler, kelime çiftleri, TF-IDF anahtar kelimeleri, duygu eğilimi, uzunluk karşılaştırması) sitede görselleştirilir.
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
svg-odevi/                                        → SVG kod manipülasyonu ödevi (RAWGraphs önce/sonra)
```

## SVG kod manipülasyonu ödevi
Colab analizindeki masal verisiyle RAWGraphs'ta baloncuk grafiği oluşturuldu, SVG çıktısı kod editöründe düzenlendi. Ayrıntılar: [`svg-odevi/README.md`](svg-odevi/README.md) · Canlı sayfa: https://ozgulidil4-lgtm.github.io/bir-varmis-masal-atlasi-final/svg-odevi/

## Harici CSS ve JS yapısı
Vizede tek bir `index.html` dosyası olan site, **HTML, CSS ve JavaScript olmak üzere üç ayrı dosyaya** ayrıldı.

- `index.html` içinde iç `<style>` ya da iç `<script>` bloğu yoktur.
- Stil dosyası `<head>` içinde `<link rel="stylesheet" href="style.css">` ile bağlanır.
- Betik dosyası `</body>` kapanmadan hemen önce `<script src="script.js"></script>` ile bağlanır. Böylece betik çalıştığında sayfadaki bütün öğeler yüklenmiş olur.
- Sayfadaki 12 stil bloğu `style.css` içinde, 4 betik bloğu `script.js` içinde aynı sırayla ve yorum satırlarıyla ayrılmış bölümler hâlinde durur. Sıra korunduğu için sonraki kurallar öncekileri yine aynı şekilde geçersiz kılar.

## Çalıştırma
1. Depoyu indirin ya da klonlayın.
2. `index.html`, `style.css`, `script.js` ve `masal_analiz_sonuclari.json` dosyalarını **aynı klasörde** tutun.
3. `index.html` dosyasını tarayıcıda açın. Kurulum gerekmez; yalnızca **Kültür Keşfi** (Wikipedia API) bölümü için internet bağlantısı gerekir.

## Gereksinim kontrolü (External CSS ve JS ödevi)
- [x] HTML, CSS ve JavaScript üç ayrı dosyada (`index.html`, `style.css`, `script.js`)
- [x] CSS harici dosya olarak bağlı
- [x] JavaScript harici dosya olarak bağlı
- [x] Site ayrıştırmadan önceki hâliyle aynı görünür ve aynı çalışır
- [x] Depo herkese açık, GitHub Pages ile yayında

## Vize sürümü
Vizede teslim edilen ilk sürüm ayrı bir depoda: https://github.com/ozgulidil4-lgtm/bir-varmis-masal-atlasi

🎬 **Vize sunum videosu:** https://www.youtube.com/watch?v=S6DHLm4jcbs

## Teknolojiler
HTML · CSS · JavaScript · Wikipedia REST API · Python (Google Colab)

---
İdil Özgül · 86240056 · Programlamaya Giriş
