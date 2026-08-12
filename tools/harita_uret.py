"""Magaza konumu icin statik harita gorseli uretir.

OpenStreetMap karolarindan (z17) 840x420 bir gorsel birlestirir, merkeze
marka yesili bir konum ignesi cizer ve ODbL geregi atif metnini gomer.
Cikti: assets/img/harita.webp  (2x; sayfada 420x210 gosterilir)
"""
import io
import math
import os
import time
import urllib.request

LAT, LON = 41.0365838, 28.6788205        # Dagci Dogal, Esenyurt
Z = 17
W, H = 840, 420
TILE = 256
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img", "harita.webp")
UA = "qr.dagcidogal.com/1.0 (static store map; contact info@dagcidogal.com)"

FOREST = (38, 68, 26)
CREAM = (247, 243, 234)

from PIL import Image, ImageDraw, ImageFont


def latlon_to_px(lat, lon, z):
    """WGS84 -> global karo piksel koordinati."""
    n = TILE * 2 ** z
    x = (lon + 180.0) / 360.0 * n
    s = math.sin(math.radians(lat))
    y = (0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi)) * n
    return x, y


CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tiles")
os.makedirs(CACHE, exist_ok=True)


def fetch_tile(z, x, y):
    """Karoyu diskten oku; yoksa indir ve sakla (sunucuyu tekrar yormamak icin)."""
    p = os.path.join(CACHE, f"{z}_{x}_{y}.png")
    if os.path.exists(p):
        return Image.open(p).convert("RGB")
    url = f"https://tile.openstreetmap.org/{z}/{x}/{y}.png"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read()
    with open(p, "wb") as f:
        f.write(data)
    time.sleep(0.12)          # karo sunucusuna nazik davran
    return Image.open(io.BytesIO(data)).convert("RGB")


cx, cy = latlon_to_px(LAT, LON, Z)
left, top = cx - W / 2, cy - H / 2

tx0, ty0 = int(math.floor(left / TILE)), int(math.floor(top / TILE))
tx1, ty1 = int(math.floor((left + W) / TILE)), int(math.floor((top + H) / TILE))

canvas = Image.new("RGB", ((tx1 - tx0 + 1) * TILE, (ty1 - ty0 + 1) * TILE), (233, 229, 220))
n_tiles = 0
for tx in range(tx0, tx1 + 1):
    for ty in range(ty0, ty1 + 1):
        try:
            canvas.paste(fetch_tile(Z, tx, ty), ((tx - tx0) * TILE, (ty - ty0) * TILE))
            n_tiles += 1
        except Exception as e:
            print("karo alinamadi", tx, ty, e)
print("karo sayisi:", n_tiles)

ox, oy = left - tx0 * TILE, top - ty0 * TILE
img = canvas.crop((round(ox), round(oy), round(ox) + W, round(oy) + H))

# --- konum ignesi -----------------------------------------------------------
# 2x gorsel uretiliyor; sayfada yariya inecegi icin olculer buyuk tutuldu
d = ImageDraw.Draw(img, "RGBA")
px, py = W // 2, H // 2
R = 34                       # bas yariçapi
CY = py - R - 14             # basin merkezi (ucu tam koordinatta dursun)

d.ellipse([px - 26, py - 6, px + 26, py + 10], fill=(0, 0, 0, 60))          # golge
d.polygon([(px - 20, CY + 14), (px + 20, CY + 14), (px, py + 4)], fill=FOREST)
d.ellipse([px - R, CY - R, px + R, CY + R], fill=FOREST)
d.ellipse([px - R, CY - R, px + R, CY + R], outline=CREAM, width=7)
d.ellipse([px - 12, CY - 12, px + 12, CY + 12], fill=CREAM)

# --- OpenStreetMap atfi (ODbL geregi zorunlu) -------------------------------
label = "© OpenStreetMap"
try:
    font = ImageFont.truetype("segoeui.ttf", 18)
except OSError:
    font = ImageFont.load_default()
tw = d.textlength(label, font=font)
pad = 8
d.rectangle([W - tw - 2 * pad, H - 28, W, H], fill=(255, 255, 255, 200))
d.text((W - tw - pad, H - 24), label, font=font, fill=(70, 70, 70))

img.save(OUT, format="WEBP", quality=82, method=6)
print("harita.webp:", img.size, round(os.path.getsize(OUT) / 1024, 1), "KB")
