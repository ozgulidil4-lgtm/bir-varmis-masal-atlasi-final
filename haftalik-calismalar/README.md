# Programlamaya Giriş — Haftalık Çalışmalar

**Hazırlayan:** İdil Özgül – 86240056 · **Öğretim Üyesi:** Meral Şentürk

Bu klasör, vize sonrasında yaptığım ders içi uygulamaların ve ödevlerin ekran görüntülerini içerir. Final raporundaki **Haftalık Katkılar** bölümü bu klasöre göre düzenlenmiştir.

Vize öncesindeki 1–6. haftaların çalışmaları vize deposunda yer alır: https://github.com/ozgulidil4-lgtm/bir-varmis-masal-atlasi . Bu klasör **8. haftadan** itibaren yapılan çalışmaları içerir.

## Haftalık ders içi çalışmalar

| Hafta | Çalışma | Görseller |
|---|---|---|
| 8 | **Diziden Renkleri Kutulara Ver** (CodePen): Beş renk kodunu bir dizide (`colors`) tuttum. "Kutuları Oluştur" düğmesine `addEventListener` ile tıklama olayı bağladım; `for` döngüsü dizideki her renk için `createElement("div")` ile bir kutu oluşturup arka plan rengini veriyor. Her tıklamada `innerHTML = ""` ile eski kutular temizleniyor. "Kutuları Kapat" düğmesi kutuları kaldırıyor. HTML, CSS ve JS ayrı alanlarda; betik `<script src="script.js">` ile bağlı. | [`hafta-8/`](hafta-8/) |
| 9 | **Canvas ile üretken çizim** (CodePen): HTML'de yalnızca bir `<canvas>` öğesi var; bütün çizim JavaScript ile yapılıyor. (1) `arc(…, 0, Math.PI)` ve `fill()` ile renkleri ve boyutları diziden rastgele seçilen yarım daireler çizdim. (2) Kelime dizisinden (`Programlama`, `Tasarım`, `Yaratıcılık`, `11`) `Math.random()` ile kelime, renk ve yazı boyutu seçip `fillText` ile tuvalin rastgele yerlerine yazdım. (3) `save()`, `translate()`, `rotate()` ve `restore()` ile her kelimeyi rastgele bir açıyla döndürdüm; önce sol üstteki küçük bir alana, sonra `c.width` ve `c.height` kullanarak bütün tuvale dağıttım. | [`hafta-9/`](hafta-9/) |
| 11 | **Space Explorer — API ile veri çekme** (CodePen, görsel 1–3): NASA API'lerinden veri çeken bir uzay sayfası. "Picture of the Day" bölümü günün astronomi görselini getiriyor; arama kutusu ve düğmeyle aranan konunun (örneğin Venüs) görselleri başlık ve tarihiyle kartlar hâlinde listeleniyor; "Discover Planets" düğmeleri seçilen gezegenin görsellerini getiriyor. Öğeler `getElementById` ile seçildi, sonuçlar JavaScript ile sayfaya eklendi.<br>**Haber verisi analizi** (Google Colab, görsel 4–7): Google News RSS'ten 100 teknoloji haberini (başlık, kaynak, tarih, bağlantı) çekip `pandas` tablosuna aktardım. `matplotlib` ile en çok haber yayımlayan 10 kaynağın çubuk grafiğini ve haberlerin günlere göre dağılımını gösteren çizgi grafiğini, `wordcloud` ile başlıklardan kelime bulutunu oluşturdum. | [`hafta-11/`](hafta-11/) |

## Ödevler

Dönem içinde verilen iki ödev, haftalık ders çalışmalarından ayrı tutuldu. Her ödevin tam projesi depodaki kendi klasöründedir.

| Ödev | Çalışma | Görseller | Proje klasörü |
|---|---|---|---|
| **1. Ödev:** External CSS ve JS ile Projenizi Yapılandırma | Vize projesindeki CSS ve JavaScript harici `style.css` ve `script.js` dosyalarına ayrıldı; HTML'deki `onclick` nitelikleri kaldırılıp olaylar `addEventListener` ile bağlandı. | [`odev-1-external-css-js/`](odev-1-external-css-js/) | [`../odev-1-external-css-js/`](../odev-1-external-css-js/) |
| **2. Ödev:** SVG Kod Manipülasyonu (RAWGraphs önce/sonra) | Colab analizindeki masal verisiyle RAWGraphs'ta baloncuk grafiği oluşturuldu; SVG çıktısı kod editöründe düzenlenip önce/sonra sayfası hazırlandı. | [`odev-2-svg-manipulasyonu/`](odev-2-svg-manipulasyonu/) | [`../odev-2-svg-manipulasyonu/`](../odev-2-svg-manipulasyonu/) |

### Görsel listesi
**1. Ödev — External CSS ve JS**
1. `1-site-ana-sayfa.png` — Harici dosyalarla çalışan sitenin ana sayfası
2. `2-site-okuma-ekrani.png` — Okuma ekranı (düğmeler `addEventListener` ile çalışıyor)
3. `3-kod-index-html.png` — `index.html`: `<link>` ve `<script src>` bağlantıları, `data-*` nitelikli düğmeler
4. `4-kod-script-js.png` — `script.js`: olay dinleyicileri bölümü
5. `5-kod-style-css.png` — `style.css`: harici stil dosyasının başı

**2. Ödev — SVG Kod Manipülasyonu**
1. `1-once-sonra-sayfasi.png` — Önce/sonra karşılaştırma sayfası
2. `2-ham-rawgraphs-ciktisi.png` — RAWGraphs'tan alınan ham SVG
3. `3-duzenlenmis-grafik.png` — Kod editöründe düzenlenmiş SVG
4. `4-degisiklik-tablosu.png` — Yapılan değişikliklerin tablosu
