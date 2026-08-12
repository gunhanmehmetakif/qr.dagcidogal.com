#!/usr/bin/env python3
"""
QR kod ureteci — qr.dagcidogal.com adreslerinin basilabilir PNG'leri.

    python tools/qr_uret.py

Ciktilar qr-kodlar/ altina yazilir. O klasor .dockerignore'da oldugu icin
sunucuya kopyalanmaz; PNG'ler yalnizca baskiya gondermek uzere depoda durur.

Yeni bir QR eklemek icin asagidaki KODLAR listesine bir satir eklemek yeterli.
Tek bagimlilik: segno (saf Python, harici cizim kutuphanesi istemez).
"""

from pathlib import Path

import segno

# (dosya adi, QR'in acacagi adres)
KODLAR = [
    ("tanitim", "https://qr.dagcidogal.com/tanitim"),
]

# site.css'teki --forest ile ayni; beyaz zeminde kontrast orani ~13:1,
# okuyucular icin fazlasiyla yeterli
YESIL = "#26441A"
BEYAZ = "#FFFFFF"

CIKTI = Path(__file__).resolve().parent.parent / "qr-kodlar"

SCALE = 24  # 1 modul = 24 px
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
        hedef = CIKTI / f"{ad}.png"
        qr.save(hedef, scale=SCALE, border=BORDER, dark=YESIL, light=BEYAZ)

        genislik, yukseklik = qr.symbol_size(scale=SCALE, border=BORDER)
        print(
            f"{hedef.name:<16} {adres}\n"
            f"{'':<16} surum {qr.version}, {genislik}x{yukseklik} px, "
            f"hata toleransi {qr.error.upper()}"
        )


if __name__ == "__main__":
    main()
