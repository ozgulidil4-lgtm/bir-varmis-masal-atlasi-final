# Bir Varmış — Masal Atlası

Türk halk masallarını bir galaksi haritası üzerinde yıldızlar olarak sunan etkileşimli dijital masal arşivi. **Programlamaya Giriş** dersi için vizede başlatılan proje, final için metin analizi ve API entegrasyonuyla genişletildi.

🔗 **Canlı site:** https://ozgulidil4-lgtm.github.io/bir-varmis-masal-atlasi-final/

---

## Final projesinde neler var?

### 1. Web sitesi (`index.html`)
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
index.html                                        → Final web sitesi
masal_atlasi_10_masal_ve_genel_tam_analiz.ipynb   → Colab metin analizi
masal_analiz_sonuclari.json                       → Analiz sonuçları
```

## Vize sürümü
Vizede teslim edilen ilk sürüm ayrı bir depoda: https://github.com/ozgulidil4-lgtm/bir-varmis-masal-atlasi

🎬 **Vize sunum videosu:** https://www.youtube.com/watch?v=S6DHLm4jcbs

## Teknolojiler
HTML · CSS · JavaScript · Wikipedia REST API · Python (Google Colab)

---
İdil Özgül · 86240056 · Programlamaya Giriş
