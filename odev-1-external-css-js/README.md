# 1. Ödev — External CSS ve JS ile Projenizi Yapılandırma

**Ders:** Programlamaya Giriş · **Öğretim Üyesi:** Meral Şentürk
**Hazırlayan:** İdil Özgül – 86240056

Vizede tek bir HTML dosyası olarak hazırladığım **Bir Varmış – Masal Atlası** sitesi, **HTML, CSS ve JavaScript olmak üzere üç ayrı dosyaya** ayrıldı. CSS ve JavaScript, sayfaya **harici dosya** olarak bağlandı.

🔗 **Canlı sayfa:** https://ozgulidil4-lgtm.github.io/bir-varmis-masal-atlasi-final/odev-1-external-css-js/index.html

📁 **Final projesi:** https://github.com/ozgulidil4-lgtm/bir-varmis-masal-atlasi-final

🎬 **Final sunum videosu:** https://youtu.be/LnmDzkf4O-o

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

## HTML'de satır içi JavaScript bırakılmadı
Vize sürümünde düğmeler `onclick="..."` gibi niteliklerle çalışıyordu; bu da HTML'in içinde JavaScript kodu kalması demekti. Bu sürümde:

- `index.html` içindeki bütün `onclick`, `oninput` ve `onkeydown` nitelikleri kaldırıldı.
- Düğmeler yalnızca `data-*` nitelikleriyle işaretlendi:
  ```html
  <!-- Önce -->
  <button onclick="filtreSec('Macera',this)">Macera</button>
  <!-- Sonra -->
  <button data-filtre="Macera">Macera</button>
  ```
- `script.js` sonundaki **Olay dinleyicileri** bölümünde tek bir `document.addEventListener('click', …)` bütün tıklamaları karşılar ve düğmenin `data-*` değerine göre ilgili fonksiyonu çalıştırır (olay delegasyonu). Arama kutuları için `input` ve `keydown` dinleyicileri ayrıca tanımlandı.

## Ayırırken nelere dikkat edildi?
- Sayfadaki 12 stil bloğu `style.css` dosyasına, 4 betik bloğu `script.js` dosyasına **sayfadaki sırasıyla** taşındı. Her bölümün başına yorum satırı eklendi.
- CSS'te sıra önemlidir: sonra gelen kural öncekini geçersiz kılar. Sıra korunduğu için sitenin görünümü değişmedi.
- JavaScript'te de sıra önemlidir: sonraki bölümler önceki bölümlerde tanımlanan fonksiyonları kullanır (örneğin `masalAc` fonksiyonu final bölümünde genişletilir). Bu yüzden betikler tek dosyada aynı sırayla durur.
- Ayırmadan önceki ve sonraki sayfanın ekran görüntüleri karşılaştırıldı; sayfa aynı görünüyor. Her düğmeye tek tek tıklanarak eski ve yeni sürümün aynı çalıştığı kontrol edildi.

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
CSS ve JavaScript kodlarını harici dosyalara ayırırken, olay dinleyicilerini düzenlerken ve bu README'yi düzenlerken yapay zekâ aracından destek aldım. Sitenin tasarımı ve içeriği vize projemden gelir.

## Gereksinim kontrolü
- [x] HTML, CSS ve JavaScript üç ayrı dosyada (`index.html`, `style.css`, `script.js`)
- [x] CSS harici dosya olarak bağlı (`style.css`)
- [x] JavaScript harici dosya olarak bağlı (`script.js`)
- [x] HTML içinde satır içi JavaScript (`onclick` vb.) yok; olaylar `addEventListener` ile bağlı
- [x] Site ayırmadan önceki hâliyle aynı görünür ve aynı çalışır
- [x] Depo herkese açık, GitHub Pages ile yayında
