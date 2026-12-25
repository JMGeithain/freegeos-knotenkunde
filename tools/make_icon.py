#!/usr/bin/env python3
"""Programmsymbol von Knotenkunde: Kreuzknoten aus zwei Seilen auf
durchsichtigem Grund, in den 16 GEOS-Farben. Gezeichnet wird der Knoten aus
formen.py. Erzeugt Knotenkunde/kicon.goh (gross 64x40, normal 48x30, klein
32x20, Werkzeug 15x15), icon/knotenkunde-64x40.pcx zum Nachbearbeiten im
Icon-Editor und icon/vorschau.png.   Aufruf: python3 tools/make_icon.py"""
import os
from PIL import Image, ImageDraw
import formen
from seil import Seil, Bild

here = os.path.dirname(os.path.abspath(__file__))
GEOS = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),
        (170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),
        (255,85,255),(255,255,85),(255,255,255)]
T = 16                                      # durchsichtig
BLACK, YELLOW, LRED = 0, 14, 12


def knoten(W, H, dick, breit):
    """Kreuzknoten; breit = sichtbare Breite in Einheiten von formen.py"""
    A = [(-165, 16), (-105, 16), (-58, 13), (-25, 17), (8, 29), (40, 33), (64, 0), (40, -33), (8, -29), (-25, -17),
         (-58, -13), (-105, -18), (-165, -18)]
    b = Bild([Seil(A, 'OUOOUO', breite=dick), Seil([(-x, y) for x, y in A], 'UOUUOU', 'B', breite=dick)])
    im = Image.new('P', (W, H), T)
    d = ImageDraw.Draw(im)
    s = W / breit
    Q = lambda p: [(round(W / 2 - .5 + x * s), round(H / 2 - .5 + y * s)) for x, y in p]
    for _, a, u, w in b.stuecke():
        S = b.seile[a]
        i = list(range(u, w + 1, 3))
        L, R = Q(S.L[i]), Q(S.R[i])
        d.polygon(L + R[::-1], fill=YELLOW if a == 0 else LRED)
        d.line(L, fill=BLACK)
        d.line(R, fill=BLACK)
    return im


def data(im):
    """je Zeile: Maske (1 Bit), dann Farben (4 Bit)"""
    W, H = im.size
    out = []
    for y in range(H):
        row = [im.getpixel((x, y)) for x in range(W)]
        for x in range(0, W, 8):
            out.append(sum(0x80 >> k for k in range(8) if x + k < W and row[x + k] != T))
        row = [0 if v == T else v for v in row] + [0]
        out += [(row[x] << 4) | row[x + 1] for x in range(0, W, 2)]
    return out


SIZES = [('KLargeIconMoniker', 'large', 'icon', knoten(64, 40, 17, 170)),
         ('KSmallIconMoniker', 'standard', 'icon', knoten(48, 30, 17, 170)),
         ('KTinyIconMoniker', 'tiny', 'icon', knoten(32, 20, 18, 160)),
         ('KMiniIconMoniker', 'tiny', 'tool', knoten(15, 15, 24, 140))]
txt = '/* Erzeugt von tools/make_icon.py - Kreuzknoten aus zwei Seilen */\n\n'
for name, size, style, im in SIZES:
    dat, (W, H) = data(im), im.size
    txt += ('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n'
            '    color = color4;\n    cachedSize = %d, %d;\n    gstring {\n'
            '\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
            % (name, size, style, W, H, len(dat) + 6, W, H))
    txt += ',\n'.join('\t' + ', '.join('0x%02x' % v for v in dat[i:i + 16]) for i in range(0, len(dat), 16))
    txt += ',\n\tGSEndString()\n    }\n}\n\n'
open(os.path.join(here, '..', 'Knotenkunde', 'kicon.goh'), 'w').write(txt)


def rgb(im, bg, z):
    o = Image.new('RGB', im.size, bg)
    for y in range(im.height):
        for x in range(im.width):
            if im.getpixel((x, y)) != T:
                o.putpixel((x, y), GEOS[im.getpixel((x, y))])
    return o.resize((im.width * z, im.height * z), Image.NEAREST)


big = SIZES[0][3]
pcx = Image.new('P', big.size)
pcx.putpalette(sum(map(list, GEOS), []) + [0] * 720)
pcx.putdata([15 if v == T else v for v in big.getdata()])
pcx.save(os.path.join(here, '..', 'icon', 'knotenkunde-64x40.pcx'))
prev = Image.new('RGB', (680, 180), (170, 170, 170))
x = 10
for _, _, _, im in SIZES:
    prev.paste(rgb(im, (170, 170, 170), 4), (x, 10)); x += im.width * 4 + 15
prev.save(os.path.join(here, '..', 'icon', 'vorschau.png'))
