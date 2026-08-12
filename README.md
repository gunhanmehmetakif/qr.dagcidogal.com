# qr.dagcidogal.com

Dağcı Doğal QR kodlarının yönlendiği statik sayfalar.

| Adres | Sayfa |
|---|---|
| `qr.dagcidogal.com/dagcidogal` | Dijital kartvizit |

## Yerelde çalıştırma

**En kolayı:** klasördeki `onizle.bat` dosyasına çift tıklayın. Küçük bir
sunucu başlatır ve tarayıcıda kartviziti açar. Kapatmak için siyah pencerede
`Ctrl+C`.

Elle çalıştırmak isterseniz, proje klasöründe:

```bash
python -m http.server 8099
# → http://localhost:8099/dagcidogal
```

Dosyayı düzenleyip tarayıcıda `Ctrl+F5` yapmanız yeterli; sunucuyu yeniden
başlatmaya gerek yok.

### Sunucudaki haliyle birebir test (Docker)

`onizle.bat` sadece dosyaları sunar. nginx ayarlarını (temiz adresler, 404
sayfası, önbellek başlıkları) de test etmek isterseniz Docker Desktop açıkken:

```bash
docker build -t qr-dagcidogal .
docker run --rm -p 8099:80 qr-dagcidogal
# → http://localhost:8099/dagcidogal
```

## Yapı

- Saf HTML + CSS, build adımı yok
- Ortak stil: `assets/css/site.css`
- Her QR sayfası kendi klasöründe `index.html` olarak durur

## Yayına alma

VPS üzerindeki **Coolify** bu depoyu izler; `main` dalına push edildiğinde
otomatik olarak çeker ve deploy eder. Sunum `Dockerfile` + `nginx.conf`
(nginx alpine, port 80) ile yapılır.

Ayrıntılar ve katkı kuralları için `CLAUDE.md` dosyasına bakın.
