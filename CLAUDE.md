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
/assets/css/site.css    → tüm sayfaların ortak stili
/assets/img/            → logo.svg, favicon.svg
/assets/vcf/            → rehbere eklenen .vcf kartları
404.html, robots.txt, sitemap.xml
Dockerfile, nginx.conf   → Coolify'ın kullandığı sunum yapılandırması
```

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

## Ortak stil sistemi

`assets/css/site.css` içindeki CSS değişkenleri:

| Değişken | Renk | Kullanım |
|---|---|---|
| `--forest` | `#1E3A2F` | ana kurumsal yeşil |
| `--forest-dk` | `#12241D` | koyu geçiş / zemin |
| `--moss` | `#3E6B54` | ikincil yeşil |
| `--honey` | `#C8912F` | altın vurgu |
| `--paper` | `#F7F3EA` | sayfa arka planı |
| `--ink` / `--ink-soft` | `#16211C` / `#5C6B63` | metin |

Yazı tipleri: başlıklar **Fraunces**, gövde **Inter** (Google Fonts).

Hazır bileşenler: `.card`, `.hero`, `.identity`, `.section`, `.actions` +
`.action`, `.links` + `.link`, `.info`, `.footer-actions`, `.btn`, `.toast`.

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
