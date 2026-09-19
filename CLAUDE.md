# qr.dagcidogal.com

Dağcı Doğal'ın QR kodlarının açtığı **statik** sayfaların deposu.
Ürün paketlerine / sipariş kolilerine basılan QR kodlar bu adrese yönlenir.

## Temel kurallar

- **Sadece statik HTML + CSS.** Build adımı, framework, npm, panel veya
  yönetim arayüzü **yok**. Bir sayfa değişecekse HTML dosyası doğrudan
  düzenlenir.
- **Backend yok, veritabanı yok, form gönderimi yok.**
- Dil: **Türkçe**. Ton: kurumsal, sade, profesyonel.
- Sayfalar önce **mobil** için tasarlanır — ziyaretçilerin tamamına yakını
  QR okutan telefonlardan gelir.
- Harici JS kütüphanesi kullanılmaz. Gereken küçük JS sayfanın içine
  `<script>` olarak yazılır.

## Klasör yapısı

```
/                       → index.html   (QR sayfalarının listesi, noindex)
/dagcidogal/            → index.html   (dijital kartvizit)
/poset/                 → index.html   (kartvizitin poşet kopyası)
/tanitim                → klasörü yok! nginx.conf'ta 302 yönlendirme
/assets/css/site.css    → tüm sayfaların ortak stili
/assets/img/            → web için optimize marka görselleri
/assets/vcf/            → rehbere eklenen .vcf kartları
/logo/                  → marka kaynak dosyaları (yayınlanmaz, .dockerignore)
/qr-kodlar/             → basılacak QR dosyaları (yayınlanmaz, .dockerignore)
404.html, robots.txt, sitemap.xml
Dockerfile, nginx.conf   → Coolify'ın kullandığı sunum yapılandırması
```

### Görseller

| Dosya | Kullanım |
|---|---|
| `logo.webp` | renkli logo — açık zeminde |
| `logo-ters.webp` | krem logo — koyu yeşil başlıkta |
| `kapak.webp` | kartın üstündeki banner — mağaza içi fotoğrafı, 2.075 oranında kesilmiş |
| `desen.webp` | sayfa arka planı |
| `harita.webp` | mağaza konumu haritası (840×420, sayfada 2× olarak yarısı) |
| `og.jpg` | WhatsApp/Facebook paylaşım önizlemesi (1200×630) |
| `favicon.png`, `apple-touch-icon.png` | sekme ve ana ekran ikonu |
| `platform/*.png` | Trendyol, Hepsiburada, n11, Instagram, Facebook, YouTube logoları |
| `kudret-nari.webp` | Kudret Narı ürün fotoğrafı — `/nar-i-kudret` sayfasında, kaynağı `logo/kudret-nari-kavanoz.webp` |

`kapak.webp` **CSS'te kırpılmaz** — `.cover` `aspect-ratio: 1000/482` (≈2.075)
kullanır, yani görsel banner oranında dosyanın kendisinde kesilmiştir. Fotoğraf
değişirse yeni dosya da aynı orana getirilmeli, yoksa CSS'teki oran güncellenmeli.

Şu anki banner `logo/image copy 2.png` dosyasından kesildi; soldaki tanıtım
yazısı kırpılarak atıldı. Kaynak yalnızca 960 px genişliğinde olduğu için
banner yüksek çözünürlüklü telefonlarda hafif yumuşak görünür — daha büyük
bir mağaza fotoğrafı gelirse aynı oranda kesilip değiştirilmeli.

Platform logoları `https://www.google.com/s2/favicons?domain=<alan>&sz=128`
ile indirilip yerelde tutuluyor; sayfa dışarıya hiçbir istek atmaz.

### Harita

`harita.webp` **statik bir görseldir** — gömülü harita, iframe veya API anahtarı
yok, sayfa hiçbir harita servisine istek atmaz. OpenStreetMap karolarından
(zoom 17) birleştirilip merkeze marka yeşili iğne çizilerek üretildi.
Görselin sağ altındaki `© OpenStreetMap` atfı **ODbL lisansı gereği zorunludur,
silinmemeli**.

Mağaza koordinatı: **41.0365838, 28.6788205** (Google Haritalar kaydından).
Yol tarifi bağlantıları adres metni yerine bu koordinatı kullanır — Doğan
Araslı Bulvarı çok uzun olduğu için adresle arama yanlış noktaya düşebiliyor.

Konum değişirse harita yeniden üretilmeli:

```bash
# tools/harita_uret.py içindeki LAT / LON değerlerini güncelle, sonra:
python tools/harita_uret.py
```

Betik karoları `tools/tiles/` altında önbelleğe alır (git'e girmez) ve
`assets/img/harita.webp` dosyasını yeniden yazar. `tools/` klasörü sunucuya
kopyalanmaz.

Kaynak dosyalar `/logo/` altında durur; `assets/img/` içindekiler bunlardan
küçültülüp optimize edilerek üretilmiştir. Yeni bir marka görseli gelirse
önce `/logo/` içine konur, sonra web boyutuna indirilip `assets/img/`e yazılır.

## Yeni QR sayfası ekleme

`qr.dagcidogal.com/menu` gibi temiz bir adres için:

1. Kök dizinde `menu/` klasörü aç, içine `index.html` koy.
2. Stil için `/assets/css/site.css` dosyasını bağla; sayfaya özel renk
   gerekiyorsa `:root` değişkenlerini o sayfada override et.
3. Tüm yolları **kökten mutlak** yaz (`/assets/...`), göreli yazma —
   adres sonunda `/` olmadan da çalışması gerekir.
4. Kök `index.html` içindeki listeye ve `sitemap.xml`'e satırı ekle.

Dockerfile `COPY . .` yaptığı için yeni klasör **otomatik** imaja girer;
ayrıca bir şey eklemeye gerek yok.

## Yönlendirme adresleri (sayfa değil)

Bazı QR adresleri sayfa göstermez, doğrudan başka bir adrese gönderir.
Bunların **klasörü yoktur** — tamamı `nginx.conf` içindeki *Yönlendirmeler*
bloğunda tanımlıdır. `/tanitim` klasörü aramak boşuna, dosya yok.

Yayındaki yönlendirmeler:

| Adres | Hedef |
|---|---|
| `/tanitim` | `https://dagcidogal.com/` |

**Hedefi değiştirmek:** `nginx.conf` içindeki ilgili `return 302 ...` satırını
düzenle, `main`'e push et. Coolify yeniden deploy edince anında geçerli olur.

Yeni yönlendirme eklerken kalıbı aynen kopyala:

```nginx
location ~* ^/kampanya/?$ {
    return 302 https://ornek.com/hedef;
}
```

- **302 kullanılır, 301 kullanılmaz.** 301'i tarayıcı süresiz önbelleğe alır;
  hedef değişse bile QR okutan kişi eski adrese gitmeye devam eder. Yönlendirme
  hedefinin ileride değişebileceği varsayılır, bu yüzden her zaman 302.
- `~*` ve `/?$` bilerek yazılır: QR kodlar bazen daha küçük kalsın diye adresi
  büyük harfle kodlar (`/TANITIM`), ayrıca sondaki `/` olsa da olmasa da
  çalışması gerekir.
- Bu bloklar `location /` bloğundan **önce** durur; nginx'te regex konumlar
  önek konumlardan öncelikli olduğu için sıra aslında kritik değil, ama
  okunurluk için yukarıda tutulur.
- Kök `index.html` listesine `.link__tag` etiketiyle eklenir.
  **`sitemap.xml`'e eklenmez** — yönlendirme indekslenecek içerik değildir.

## QR kodu üretme

Basılacak QR kodları `tools/qr_uret.py` ile üretilir, çıktılar `qr-kodlar/`
altına yazılır. Bu klasör `.dockerignore`'da — dosyalar siteye **yayınlanmaz**,
yalnızca matbaaya gitmek üzere depoda durur.

```bash
python tools/qr_uret.py
```

Yeni bir kod için betikteki `KODLAR` listesine `("dosya-adi", "adres")` satırı
ekleyip betiği yeniden çalıştır. Tek bağımlılık `segno` (saf Python).

Her adres için **iki dosya** üretilir:

| Dosya | Kullanım |
|---|---|
| `<ad>.svg` | vektör — **matbaaya tercihen bu gönderilir**, her boyutta keskin |
| `<ad>.png` | 1640×1640 px, 300 dpi gömülü (~13,9 cm) — Word/WhatsApp gibi SVG kabul etmeyen yerler için |

Üretim tercihleri ve nedenleri:

- **Hata toleransı `h` (%30).** Koli bandı, kırışmış etiket veya matbaa
  lekesinde bile okunsun diye. Adresler kısa olduğu için kod yine küçük kalıyor
  (`/tanitim` ve `/poset` → sürüm 4, 33×33 modül).
- **Sessiz alan 4 modül.** Standart bu; azaltılırsa okuyucular kodu bulamaz.
  Baskıda QR'ın etrafına çerçeve/yazı konacaksa bu beyaz boşluk korunmalı.
- **Modül boyu 40 px, 300 dpi.** PNG'yi baskı çözünürlüğüne çıkarır. Daha küçük
  basılırsa efektif çözünürlük artar, yani bu ölçü her baskı boyu için güvenli.
- **Renk `--forest` (`#26441A`), zemin beyaz.** Beyazla kontrast oranı ~13:1,
  okuyucular için fazlasıyla yeterli. Daha açık bir marka rengi (`--leaf` gibi)
  **kullanılmamalı** — kontrast düşer, kod okunmaz hale gelir.

Üretilen PNG baskıya gitmeden önce çözülerek doğrulanmalı:

```bash
python -c "import cv2; print(cv2.QRCodeDetector().detectAndDecode(cv2.imread('qr-kodlar/poset.png'))[0])"
```

(`opencv-python-headless` yalnızca bu doğrulama için gerekir, üretimde değil.)

## Ortak stil sistemi

`assets/css/site.css` içindeki CSS değişkenleri:

Renkler logodan örneklendi (koyu yeşil `#204010`, açık yeşil `#A0C020`):

| Değişken | Renk | Kullanım |
|---|---|---|
| `--forest` | `#26441A` | ana kurumsal yeşil |
| `--forest-dk` | `#14260D` | koyu geçiş / zemin |
| `--moss` | `#46661E` | okunaklı ikincil yeşil (metin) |
| `--leaf` / `--leaf-lt` | `#A3C62E` / `#B7DB5C` | açık yeşil vurgu (dekoratif) |
| `--clay` | `#8A5A2B` | pazaryeri ikonları |
| `--paper` | `#F4F1E6` | sayfa arka planı |
| `--ink` / `--ink-soft` | `#1A2214` / `#5D6A55` | metin |

Yazı tipleri: başlıklar **Fraunces**, gövde **Inter** (Google Fonts).

Hazır bileşenler: `.card`, `.cover` (banner), `.hero` (+ `__avatar` / `__name` /
`__role` / `__tagline`), `.section`, `.actions` + `.action`, `.links` + `.link`,
`.info`, `.footer-actions`, `.btn`, `.toast`.

Kart başlığı **banner + üzerine taşan yuvarlak logo** düzenindedir:
`.hero__avatar` koyu yeşil daire olup `margin-top: -63px` ile yüksekliğinin
yarısı kadar banner'ın üstüne biner. Daire boyutu değişirse negatif üst
boşluk da yarısı kadar güncellenmeli.

Bağlantı listesindeki platform logoları `.link__icon--brand` ile beyaz karo
içinde gösterilir; ikon `<img>` olarak konur, SVG değil.

## Git / yayına alma

Depo: <https://github.com/gunhanmehmetakif/qr.dagcidogal.com.git>
Ana dal: **`main`**. Değişiklik yapıldıktan sonra **her zaman `main`'e push edilir.**

İlk kurulum (bir kereye mahsus):

```bash
git init
git add -A
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/gunhanmehmetakif/qr.dagcidogal.com.git
git push -u origin main
```

Sonraki her değişiklikte:

```bash
git add -A
git commit -m "kısa açıklama"
git push origin main
```

Commit mesajları Türkçe ve kısa yazılır (örn. `dagcidogal: telefon numarası güncellendi`).

### Yayına alma — Coolify (VPS)

Site VPS üzerindeki **Coolify** ile yayınlanıyor. Coolify bu depoyu izliyor;
**`main`'e push edildiği anda otomatik olarak çeker ve yeniden deploy eder.**
Elle yapılacak başka bir adım yok — deploy = push.

Sunum `Dockerfile` + `nginx.conf` ile yapılır (Coolify build pack: *Dockerfile*):

- `nginx:1.27-alpine` üzerine tüm statik dosyalar kopyalanır, port **80**.
- `try_files $uri $uri/ =404` → `/dagcidogal` gibi temiz adresler klasördeki
  `index.html`'i açar.
- HTML `no-cache` ile sunulur; sayfa güncellenince QR okutan kişi eski
  sürümü görmez. `/assets/` 5 dakika cache'lenir.
- `.vcf` dosyaları `text/vcard` tipiyle sunulur (rehbere ekleme çalışsın diye).
- Bulunamayan adresler `404.html`'e düşer.

nginx davranışını değiştirmek gerekirse `nginx.conf` düzenlenir; push
yeterlidir. GitHub Pages kullanılmıyor, bu yüzden depoda `CNAME` dosyası yok.

## Sayfa sahibi bilgileri

`dagcidogal/index.html` içindeki iletişim verileri dosyanın başındaki
yorum bloğunda listelenmiştir. Bir bilgi değişince hem HTML'deki ilgili
satırı hem `assets/vcf/dagcidogal.vcf` dosyasını hem de sayfa sonundaki
JSON-LD bloğunu birlikte güncelle — üçü de aynı veriyi taşır.
