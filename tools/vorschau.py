"""Zeichnet Knoten zur Kontrolle als PNG."""
import sys, math
import cairocffi as cairo
from seil import FINE, W

FARB = {'A': (.94, .84, .58), 'B': (.55, .72, .95), 'M': (.75, .77, .80), 'An': (.98, .58, .2), 'Bn': (.2, .45, .9)}


def male(c, bild, bis=None, neu=None):
    for q in bild.stuecke(bis, neu):
        c.new_path()
        if q[0] == 'H':
            H = bild.holz[q[1]]
            if H.art == 'P':
                c.arc(H.x, H.y, H.r, 0, 7); c.set_source_rgb(.72, .52, .32); c.fill_preserve(); c.set_source_rgb(0, 0, 0); c.stroke()
                continue
            c.set_source_rgb(*{'H': (.72, .52, .32), 'M': (.75, .77, .8), 'L': (.85, .85, .85)}[H.art])
            P = [H.a + H.r * H.n, H.b + H.r * H.n, H.b - H.r * H.n, H.a - H.r * H.n]
            for p in P:
                c.line_to(*p)
            c.close_path(); c.fill()
            c.set_source_rgb(0, 0, 0)
            c.move_to(*P[0]); c.line_to(*P[1]); c.move_to(*P[2]); c.line_to(*P[3]); c.stroke()
            continue
        _, a, u, w = q
        S = bild.seile[a]
        i = S.proben(u, w)
        L, R = S.L[i], S.R[i]
        hell = neu and u >= neu[a]
        c.set_source_rgb(*FARB[S.art + ('n' if hell else '')])
        for p in list(L) + list(R[::-1]):
            c.line_to(*p)
        c.close_path(); c.fill()
        c.set_source_rgba(0, 0, 0, .35)
        for k in range(len(i) - 1):
            c.move_to(*L[k]); c.line_to(*R[k + 1])
        c.stroke()
        c.set_source_rgb(0, 0, 0)
        for E in (L, R):
            for p in E:
                c.line_to(*p)
            c.stroke()
        e = (bis or [len(s.p) - 1 for s in bild.seile])[a]
        if w == e and S.ende[1]:
            c.set_source_rgb(.7, 0, 0); c.set_line_width(3)
            c.move_to(*L[-1]); c.line_to(*R[-1]); c.stroke(); c.set_line_width(1)


def tafel(bilder, datei, cols=3, zw=560, zh=360):
    n = len(bilder)
    rows = (n + cols - 1) // cols
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * zw, rows * zh)
    c = cairo.Context(sf)
    c.set_source_rgb(1, 1, 1); c.paint()
    for i, b in enumerate(bilder):
        b, bis, neu = b if isinstance(b, tuple) else (b, None, None)
        xs = [p for s in b.seile for p in s.p[:, 0]] + [p[0] for h in b.holz for p in (h.a, h.b)]
        ys = [p for s in b.seile for p in s.p[:, 1]] + [p[1] for h in b.holz for p in (h.a, h.b)]
        l, r, t, u = min(xs) - 10, max(xs) + 10, min(ys) - 10, max(ys) + 10
        m = min(zw / (r - l), zh / (u - t), 2.4)
        c.save()
        c.translate(i % cols * zw + zw / 2, i // cols * zh + zh / 2)
        c.scale(m, m); c.translate(-(l + r) / 2, -(t + u) / 2)
        c.set_line_width(1)
        try:
            male(c, b, bis, neu)
        except Exception as e:
            print(e)
        c.restore()
        c.set_source_rgb(0, 0, 0); c.set_font_size(16)
        c.move_to(i % cols * zw + 6, i // cols * zh + 18); c.show_text('%d %s' % (i, b.name))
    sf.write_to_png(datei)
