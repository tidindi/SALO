# -*- coding: utf-8 -*-
"""Hjelpeverktøy for bildearbeid.

  python3 verktoy.py bilde <fil.jpg> [maks]     – skaler og lagre til bilder/
  python3 verktoy.py del <kilde.jpg> <navn>     – lag delebilde 1200x630
  python3 verktoy.py lett                       – komprimer bilder til forhåndsvisning
  python3 verktoy.py ubrukt                     – finn bildefiler som ikke er i bruk
"""
import os, sys, glob, re
from PIL import Image, ImageDraw

HER = os.path.dirname(os.path.abspath(__file__))
BILDER = next((k for k in (os.path.join(HER, "bilder"), "/home/claude/bilder")
               if os.path.isdir(k)), os.path.join(HER, "bilder"))
LETT = "/home/claude/bilder-lett"
NETTSTED = "/home/claude/nettsted"

MAKS = 1600          # lengste side på casebilder
KVALITET = 80


def skaler(kilde, utnavn, maks=MAKS, kvalitet=KVALITET):
    """Skalerer et bilde og legger det i bilder/."""
    im = Image.open(kilde).convert("RGB")
    før = im.size
    if max(im.size) > maks:
        s = maks / max(im.size)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    ut = os.path.join(BILDER, utnavn)
    im.save(ut, "JPEG", quality=kvalitet, optimize=True, progressive=True)
    print(f"{utnavn}: {før[0]}x{før[1]} → {im.size[0]}x{im.size[1]}, "
          f"{os.path.getsize(ut)//1024} KB")


def delebilde(kildenavn, utnavn, fra_toppen=False):
    """Lager delebilde 1200x630 med sort bunnstripe og hvit logo.
    Brukes som og:image. Kjøres på nytt når hovedbildet på en case endres."""
    B, H, STRIPE = 1200, 630, 96
    im = Image.open(os.path.join(BILDER, kildenavn)).convert("RGB")
    fm, fk = B / H, im.width / im.height
    if fk > fm:
        nh, nb = H, round(im.width * H / im.height)
    else:
        nb, nh = B, round(im.height * B / im.width)
    im = im.resize((nb, nh), Image.LANCZOS)
    y = 0 if fra_toppen else (nh - H) // 2
    im = im.crop(((nb - B) // 2, y, (nb - B) // 2 + B, y + H))

    ImageDraw.Draw(im).rectangle([0, H - STRIPE, B, H], fill=(13, 13, 13))
    logo = Image.open(os.path.join(BILDER, "salo-logo.png"))
    l = logo.resize((round(logo.width * 40 / logo.height), 40), Image.LANCZOS)
    hvit = Image.new("RGBA", l.size, (255, 255, 255, 255))
    hvit.putalpha(l.split()[3])
    im.paste(hvit, (40, H - STRIPE + (STRIPE - 40) // 2), hvit)

    ut = os.path.join(BILDER, utnavn)
    im.save(ut, "JPEG", quality=82, optimize=True, progressive=True)
    print(f"{utnavn}: {os.path.getsize(ut)//1024} KB")


def lette_bilder(hoyde=300, kvalitet=58):
    """Komprimerte bilder til forhåndsvisningsfilen.
    MÅ kjøres hver gang nye bilder er lagt inn, ellers blir de tomme i
    forhåndsvisningen."""
    import shutil
    kilde = os.path.join(NETTSTED, "assets/img")
    if os.path.isdir(LETT):
        shutil.rmtree(LETT)
    os.makedirs(LETT)
    for f in sorted(os.listdir(kilde)):
        p, u = os.path.join(kilde, f), os.path.join(LETT, f)
        im = Image.open(p)
        if f.endswith(".png"):
            if f == "salo-logo.png":
                im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
            im.save(u, "PNG", optimize=True)
        else:
            w, h = im.size
            if h > hoyde:
                im = im.resize((round(w * hoyde / h), hoyde), Image.LANCZOS)
            im.convert("RGB").save(u, "JPEG", quality=kvalitet, optimize=True, progressive=True)
    print(f"{len(os.listdir(LETT))} lette bilder")


def ubrukte():
    """Lister bildefiler som ikke er referert i noen generert side."""
    brukt = set()
    for root, _, files in os.walk(NETTSTED):
        for f in files:
            if not f.endswith((".html", ".webmanifest")):
                continue
            s = open(os.path.join(root, f), encoding="utf-8").read()
            brukt |= set(re.findall(r'assets/img/([^"\')\s]+)', s))
    alle = {f for f in os.listdir(BILDER) if f.endswith((".jpg", ".png"))}
    rest = sorted(alle - brukt - {"favicon.ico"})
    print("Ubrukte bildefiler:", len(rest))
    for f in rest:
        print("  ", f, os.path.getsize(os.path.join(BILDER, f)) // 1024, "KB")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
    elif sys.argv[1] == "bilde":
        maks = int(sys.argv[3]) if len(sys.argv) > 3 else MAKS
        skaler(sys.argv[2], os.path.basename(sys.argv[2]), maks)
    elif sys.argv[1] == "del":
        delebilde(sys.argv[2], sys.argv[3], "top" in sys.argv)
    elif sys.argv[1] == "lett":
        lette_bilder()
    elif sys.argv[1] == "ubrukt":
        ubrukte()
    else:
        print(__doc__)
