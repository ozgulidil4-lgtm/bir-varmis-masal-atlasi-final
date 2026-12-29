# 2. Ödev — SVG Kod Manipülasyonu: Önce & Sonra

**Ders:** Programlamaya Giriş · **Öğretim Üyesi:** Meral Şentürk
**Hazırlayan:** İdil Özgül – 86240056

RAWGraphs 2.1 ile oluşturulan baloncuk grafiğinin (Bubble chart) SVG çıktısı, Illustrator yerine **kod editöründe** düzenlendi. Ham çıktı ile düzenlenmiş hâl tek bir sayfada yan yana karşılaştırılır.

🔗 **Canlı sayfa:** https://ozgulidil4-lgtm.github.io/bir-varmis-masal-atlasi-final/odev-2-svg-manipulasyonu/index.html

📁 **Final projesi:** https://github.com/ozgulidil4-lgtm/bir-varmis-masal-atlasi-final

🎬 **Final sunum videosu:** https://youtu.be/LnmDzkf4O-o

## Veri
Veri, final projesindeki Google Colab metin analizinden (`../masal_analiz_sonuclari.json`) alındı. Grafik, Masal Atlası'ndaki 10 masalı üç ölçüyle karşılaştırır:

| Sütun | Anlamı | Grafikte |
|---|---|---|
| `kelime_sayisi` | Masalın toplam kelime sayısı | Yatay eksen |
| `farkli_kelime` | Farklı anlamlı kelime sayısı | Dikey eksen |
| `olumlu_kelime` | Sözlük tabanlı olumlu kelime sayısı | Daire alanı |
| `kategori` | Masal kategorisi | Etiket |
| `masal` | Masalın adı | Etiket |

**Bulgu:** Masallar uzadıkça farklı kelime sayısı da neredeyse doğrusal olarak artıyor. Kırkıncı Oda en uzun ve en zengin söz dağarcığına sahip masal. Üç Turunçlar ise en çok olumlu kelime içeren masal.

## Dosyalar
```
odev-2-svg-manipulasyonu/
├── index.html               → Önce/sonra karşılaştırma sayfası
├── style.css                → Sayfanın harici stil dosyası
├── masal_veri_seti.csv      → RAWGraphs'a yapıştırılan veri
├── ham-rawgraphs-cikti.svg  → RAWGraphs'tan alınan, hiç değiştirilmemiş SVG (önce)
├── duzenlenmis-grafik.svg   → Kod editöründe düzenlenmiş SVG (sonra)
└── before-after-sunum.pdf   → Sayfanın PDF hâli
```

## RAWGraphs ayarları
Bubble chart · X Axis: `kelime_sayisi` · Y Axis: `farkli_kelime` · Size: `olumlu_kelime` · Color: `kategori` · Label: `masal` · Tuval 805 × 600 px (varsayılan).

## Kod editöründe yapılan değişiklikler
| Konu | Önce | Sonra |
|---|---|---|
| Ölçeklenebilirlik | Sabit `width="805" height="600"` | `viewBox="0 0 920 640"` |
| CSS | Her etikette tekrar eden satır içi `style` | Tek `<style>` bloğu ve sınıflar (`.bubble-item`, `.grid-line`, `.avg-line`, `.leader-line`) |
| Renk | Beş varsayılan renk, beyaz zemin | Masal Atlası renkleri: gece mavisi `#081326`, altın `#D8B66A`, krem `#F4EBDD` |
| Daire boyutu | Yarıçap 0–8 px, 0 değeri görünmez | Alan değerle orantılı (karekök ölçek), 0 değeri boş halka |
| Etiketler | Merkezde, sol altta üst üste | Yan yana etiket + kategori + kelime sayısı, kalabalık bölgede kılavuz çizgiler |
| Bağlam | Başlık, lejant, ızgara yok | Başlık, alt başlık, boyut lejantı, ızgara, iki ortalama çizgisi (454 kelime, 292 farklı kelime), kaynak notu |
| Erişilebilirlik | Yok | `<title>`, `<desc>`, her masalda ipucu, `:hover` ile odaklama |

**Renk kararı:** Beş kategoriyi beş ayrı renkle göstermek küçük dairelerde ve renk körlüğünde ayırt edilemiyordu. Bu yüzden tüm daireler tek altın renkte bırakıldı, kategori ise her masalın etiketinde yazıyla verildi.

## İsimlendirme kuralları
- `snake_case`: CSV sütunları ve veri dosyası (`kelime_sayisi`, `masal_veri_seti.csv`)
- `kebab-case`: CSS sınıfları, SVG `id`'leri ve SVG dosya adları (`.bubble-item`, `#item-kirkinci-oda`, `duzenlenmis-grafik.svg`)
- `camelCase`: SVG'nin kendi nitelikleri (`viewBox`)

## Yapay zekâ kullanımı
RAWGraphs grafiğini oluştururken, SVG kodunu düzenlerken ve karşılaştırma sayfasını hazırlarken yapay zekâ aracından destek aldım. Grafiğin verisi kendi final projemdeki Colab metin analizinden gelir. Tasarım kararlarını (renk, etiket yerleşimi, ölçek) bu README'de ve karşılaştırma sayfasında gerekçeleriyle açıkladım.

## Çalıştırma
Klasördeki dosyaları birlikte tutup `index.html` dosyasını tarayıcıda açın. Kurulum ve internet bağlantısı gerekmez.
