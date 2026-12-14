# 1. Ödev — External CSS ve JS ile Projenizi Yapılandırma

**Ders:** Programlamaya Giriş · **Öğretim Üyesi:** Meral Şentürk
**Hazırlayan:** İdil Özgül – 86240056

Vizede tek bir HTML dosyası olarak hazırladığım **Bir Varmış – Masal Atlası** sitesi, **HTML, CSS ve JavaScript olmak üzere üç ayrı dosyaya** ayrıldı. CSS ve JavaScript, sayfaya **harici dosya** olarak bağlandı.

🔗 **Canlı sayfa:** https://ozgulidil4-lgtm.github.io/bir-varmis-masal-atlasi-final/odev-1-external-css-js/index.html

## Dosya yapısı
```
odev-1-external-css-js/
├── index.html  → Sayfanın HTML yapısı ve içeriği (galaksi haritası, kütüphane, okuma ekranı)
├── style.css   → Harici CSS: renkler, galaksi haritası, yerleşim, mobil uyum
├── script.js   → Harici JavaScript: masal verisi ve tüm etkileşimler, Wikipedia API
└── README.md   → Bu dosya
```

## Dosyalar nasıl bağlandı?
- `index.html` içinde iç `<style>` ya da iç `<script>` bloğu yoktur.
- Stil dosyası `<head>` içinde bağlanır:
  ```html
  <link rel="stylesheet" href="style.css">
  ```
- Betik dosyası `</body>` kapanmadan hemen önce bağlanır. Böylece betik çalıştığında sayfadaki bütün öğeler yüklenmiş olur:
  ```html
  <script src="script.js"></script>
  ```

## Ayırırken nelere dikkat edildi?
- Sayfadaki 12 stil bloğu `style.css` dosyasına, 4 betik bloğu `script.js` dosyasına **sayfadaki sırasıyla** taşındı. Her bölümün başına yorum satırı eklendi.
- CSS'te sıra önemlidir: sonra gelen kural öncekini geçersiz kılar. Sıra korunduğu için sitenin görünümü değişmedi.
- JavaScript'te de sıra önemlidir: sonraki bölümler önceki bölümlerde tanımlanan fonksiyonları kullanır (örneğin `masalAc` fonksiyonu final bölümünde genişletilir). Bu yüzden betikler tek dosyada aynı sırayla durur.
- Ayırmadan önceki ve sonraki sayfanın ekran görüntüleri karşılaştırıldı; sayfa aynı görünüyor ve tarayıcı konsolunda hata yok.

## Özellikler
- **Galaksi haritası:** 10 masal, haritada yıldız ve gezegenler olarak yer alır.
- **Kütüphanem:** Arama, kategoriye göre süzme, okuma ekranı, yazı boyutu ayarı, önceki/sonraki masala geçiş.
- **Kültür Keşfi:** Wikipedia API ile canlı arama.
- **Mobil uyum:** Dar ekranlarda düzen tek sütuna iner.

## Çalıştırma
1. Depoyu indirin ya da klonlayın.
2. `index.html`, `style.css` ve `script.js` dosyalarını **aynı klasörde** tutun.
3. `index.html` dosyasını tarayıcıda açın. Kurulum gerekmez; yalnızca Kültür Keşfi bölümü için internet bağlantısı gerekir.

## Yapay zekâ kullanımı
CSS ve JavaScript kodlarını harici dosyalara ayırırken ve bu README'yi düzenlerken yapay zekâ aracından destek aldım. Sitenin tasarımı ve içeriği vize projemden gelir.

## Gereksinim kontrolü
- [x] HTML, CSS ve JavaScript üç ayrı dosyada (`index.html`, `style.css`, `script.js`)
- [x] CSS harici dosya olarak bağlı (`style.css`)
- [x] JavaScript harici dosya olarak bağlı (`script.js`)
- [x] Site ayırmadan önceki hâliyle aynı görünür ve aynı çalışır
- [x] Depo herkese açık, GitHub Pages ile yayında
