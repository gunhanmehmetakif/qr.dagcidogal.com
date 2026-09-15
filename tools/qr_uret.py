#!/usr/bin/env python3
"""
QR kod ureteci — qr.dagcidogal.com adreslerinin basilabilir PNG'leri.

    python tools/qr_uret.py

Her adres icin iki dosya uretilir:

    qr-kodlar/<ad>.png   300 dpi, baski icin yuksek cozunurluklu raster
    qr-kodlar/<ad>.svg   vektor — matbaaya tercihen bu gonderilir, her
                         boyutta keskin kalir (afis, koli, poset farketmez)

Ciktilar qr-kodlar/ altina yazilir. O klasor .dockerignore'da oldugu icin
sunucuya kopyalanmaz; dosyalar yalnizca baskiya gondermek uzere depoda durur.

Yeni bir QR eklemek icin asagidaki KODLAR listesine bir satir eklemek yeterli.
Tek bagimlilik: segno (saf Python, harici cizim kutuphanesi istemez).
"""

from pathlib import Path

import segno

# (dosya adi, QR'in acacagi adres)
KODLAR = [
    ("tanitim", "https://qr.dagcidogal.com/tanitim"),
    ("poset", "https://qr.dagcidogal.com/poset"),
    ("nar-i-kudret", "https://qr.dagcidogal.com/nar-i-kudret"),
]

# site.css'teki --forest ile ayni; beyaz zeminde kontrast orani ~13:1,
# okuyucular icin fazlasiyla yeterli
YESIL = "#26441A"
BEYAZ = "#FFFFFF"

CIKTI = Path(__file__).resolve().parent.parent / "qr-kodlar"

# 1 modul = 40 px. Tipik bir kod (surum 4, sessiz alanla 41 modul) 1640 px
# eder; 300 dpi'da ~13,9 cm demek. Daha kucuk basilirsa efektif cozunurluk
# artar, yani bu olcu her baski boyutu icin fazlasiyla guvenli.
SCALE = 40
DPI = 300  # PNG'ye gomulur ki dizgi programi dogru fiziksel boyutu bilsin
# Sessiz alan standarda gore 4 modul. Daha azi okutmayi bozar — QR'i baskida
# bir cerceve/yazi ile cevrelerken bu beyaz bosluk korunmali.
BORDER = 4

# "h" = %30 hata toleransi. Koli bandi, kirisik etiket veya matbaa lekesinde
# bile okunsun diye en yuksek seviye seciliyor; adres kisa oldugu icin
# kodun boyutu yine kucuk kaliyor.
HATA_TOLERANSI = "h"


def main() -> None:
    CIKTI.mkdir(exist_ok=True)

    for ad, adres in KODLAR:
        qr = segno.make(adres, error=HATA_TOLERANSI)

        png = CIKTI / f"{ad}.png"
        qr.save(png, scale=SCALE, border=BORDER, dark=YESIL, light=BEYAZ, dpi=DPI)

        # Vektor kopya: matbaa buyuttugunde de modul kenarlari keskin kalir.
        svg = CIKTI / f"{ad}.svg"
        qr.save(svg, scale=SCALE, border=BORDER, dark=YESIL, light=BEYAZ)

        genislik, yukseklik = qr.symbol_size(scale=SCALE, border=BORDER)
        print(
            f"{ad:<16} {adres}\n"
            f"{'':<16} surum {qr.version}, hata toleransi {qr.error.upper()}\n"
            f"{'':<16} {png.name} — {genislik}x{yukseklik} px @ {DPI} dpi "
            f"(~{genislik / DPI * 2.54:.1f} cm)\n"
            f"{'':<16} {svg.name} — vektor"
        )


if __name__ == "__main__":
    main()
