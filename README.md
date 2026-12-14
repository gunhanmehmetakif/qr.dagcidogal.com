# Dağcı Doğal Ürünler QR Sayfaları

Dağcı Doğal Ürünler için yaptığım site; canlı adres: <https://qr.dagcidogal.com/dagcidogal>.

![HTML5](https://img.shields.io/badge/HTML5-E34F26) ![CSS3](https://img.shields.io/badge/CSS3-1572B6) ![Python](https://img.shields.io/badge/Python-3776AB) ![nginx](https://img.shields.io/badge/nginx-009639)

![QR kartvizit telefonda](docs/vitrin/kapak.jpg)

<p align="center"><img src="docs/vitrin/acilis.gif" width="320" alt="Kartvizit sayfası telefonda kayarken"></p>

## Ne işe yarar

Ürün etiketlerine ve paketlere basılan QR kodları, ziyaretçileri ilgili sayfaya veya yönlendirme adresine götürür. Dijital kartvizitte mağaza bilgileri, iletişim, sipariş ve sosyal medya bağlantıları bir aradadır. Kudret Narı sayfası ürüne özel bilgileri ve sipariş bağlantılarını gösterir. Siteyi Mehmet Akif Günhan yazdı.

## Özellikler

- `/dagcidogal` adresinde dijital kartvizit, `/poset` adresinde poşet için kartvizit kopyası
- `/nar-i-kudret` adresinde ürün görseli, içerik, kullanım ve saklama bilgileri
- Arama, WhatsApp, rehbere ekleme ve yol tarifi bağlantıları
- Pazaryeri ve sosyal medya bağlantıları
- Telefon ekranına uyumlu sayfa düzeni
- `/tanitim` adresinden ana siteye geçici yönlendirme
- QR kodlarını baskı için SVG ve PNG olarak üretme

## Ekran görüntüleri

### Dijital kartvizit

![Dijital kartvizit](docs/vitrin/kartvizit.png)

### Kudret Narı

![Kudret Narı sayfası](docs/vitrin/nar-i-kudret.png)

### Telefonda

![Mobil görünüm](docs/vitrin/mobil.png)

<details>
<summary>Ham ekran görüntüleri</summary>

![Kartvizit masaüstü](docs/screenshots/1-kartvizit.png)
![Kudret Narı masaüstü](docs/screenshots/2-nar-i-kudret.png)
![Kartvizit mobil](docs/screenshots/m1-kartvizit.png)
![Kartvizit bağlantıları mobil](docs/screenshots/m2-kartvizit-baglantilar.png)
![Kudret Narı mobil](docs/screenshots/m3-nar-i-kudret.png)

</details>

## Teknolojiler

Sayfalar statik HTML ve ortak `assets/css/site.css` dosyasını kullanır. Framework, backend, veritabanı ve derleme adımı yoktur. Baskı QR kodları Python ve `segno` ile üretilir. Yayında statik dosyaları nginx sunar.

## Yerelde çalıştırma

Python kuruluysa Windows'ta `onizle.bat` dosyasını çalıştırın veya proje kökünde şu komutu kullanın:

```bash
python -m http.server 8099
```

Ardından <http://localhost:8099/dagcidogal/> adresini açın. Bu önizleme statik dosyaları sunar; `nginx.conf` içindeki yönlendirme ve 404 davranışını uygulamaz.

## Sayfa, yönlendirme ve QR ekleme

- Yeni bir sayfa için kökte bir klasör açıp içine `index.html` koyun. Ortak stili `/assets/css/site.css` yoluyla bağlayın ve varlık yollarını `/assets/...` biçiminde kökten yazın. Sayfayı kök `index.html` listesine ve `sitemap.xml` dosyasına ekleyin.
- Başka adrese giden QR için sayfa klasörü açmak yerine `nginx.conf` içindeki yönlendirme bloğuna `location ~* ^/yeni-adres/?$ { return 302 https://ornek.com/hedef; }` kuralı ekleyin. Yönlendirmeyi kök sayfa listesine ekleyin; `sitemap.xml` içine eklemeyin.
- Baskı kodu için `tools/qr_uret.py` içindeki `KODLAR` listesine `(dosya_adi, adres)` çifti ekleyin. `segno` paketini kurup betiği çalıştırın:

```bash
python -m pip install segno
python tools/qr_uret.py
```

Betik, her adres için `qr-kodlar/` altında SVG ve PNG üretir. Bu klasör yayımlanan siteye kopyalanmaz.

## Proje yapısı

```text
index.html             QR sayfaları listesi
dagcidogal/            Dijital kartvizit
poset/                 Poşet kartviziti
nar-i-kudret/          Ürün sayfası
assets/css/site.css    Ortak stil
assets/img/            Web görselleri
assets/vcf/            Rehber kartı
tools/qr_uret.py       Baskı QR kodu üretimi
nginx.conf             Sunum ve yönlendirme kuralları
Dockerfile             Yayın ortamı yapılandırması
```

## Yayına alma

Yayın ortamında Coolify, `main` dalını izler ve siteyi `Dockerfile` ile `nginx.conf` üzerinden sunar. HTML sayfaları doğrudan dosyalarında düzenlenir. Yönlendirme değişiklikleri `nginx.conf` içinde yapılır.

## Lisans ve kullanım

Kod portföy amacıyla paylaşılmıştır. Marka, logo, ürün görselleri, videolar ve metinler Dağcı Doğal Ürünler'e aittir; izinsiz kullanılamaz.
