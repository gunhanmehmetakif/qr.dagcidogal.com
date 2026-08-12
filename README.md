# qr.dagcidogal.com

Dağcı Doğal QR kodlarının yönlendiği statik sayfalar.

| Adres | Sayfa |
|---|---|
| `qr.dagcidogal.com/dagcidogal` | Dijital kartvizit |

## Yerelde çalıştırma

Herhangi bir kurulum gerekmiyor; klasörü statik olarak sunmak yeterli:

```bash
python -m http.server 8080
# → http://localhost:8080/dagcidogal
```

## Yapı

- Saf HTML + CSS, build adımı yok
- Ortak stil: `assets/css/site.css`
- Her QR sayfası kendi klasöründe `index.html` olarak durur

Ayrıntılar ve katkı kuralları için `CLAUDE.md` dosyasına bakın.
