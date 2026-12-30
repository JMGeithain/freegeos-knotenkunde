#!/usr/bin/env python3
"""Schreibt Knotenkunde/kdaten.goh aus knoten.py.

Zahlenliste eines Knotens (chunk Wn): zuerst je Schritt der Anfang des Bildes
in der Liste, dann die Bilder. Ein Bild beginnt mit dem umschliessenden
Rechteck l t r b, danach Befehle bis zur 0 (siehe kbild.goh). Eine
Seildicke sind 50 Einheiten."""
import os
import numpy as np
from seil import FINE

E = 5                       # Einheiten je Zeichenschritt in formen.py
END, ROPE, POLE, DISC, ARROW = 0, 1, 2, 3, 4
MAXN = 40                   # Stuetzstellen je Seilstueck
UML = {'ä': 0o212, 'ö': 0o232, 'ü': 0o237, 'Ä': 0o200, 'Ö': 0o205, 'Ü': 0o206, 'ß': 0o247}


def plan(k):
    """Schritte mit Index statt Stuetzpunkten, dazu der hervorgehobene Teil"""
    out, alt, vor = [], None, None
    for text, b, bis, zug in k['schritte']:
        ende = [s.bei(None if bis is None else bis[i]) for i, s in enumerate(b.seile)]
        neu = None
        if not zug:
            if b is alt:
                neu = vor if vor != ende else None
        out.append(dict(text=text, bild=b, bis=ende, neu=neu, zug=zug))
        alt, vor = b, ende
    return out


def rahmen(b):
    xs, ys = [], []
    for s in b.seile:
        for q in (s.L, s.R):
            xs += list(q[:, 0]); ys += list(q[:, 1])
    for h in b.holz:
        if h.art == 'P':
            xs += [h.x - h.r, h.x + h.r]; ys += [h.y - h.r, h.y + h.r]
            continue
        for p in (h.a, h.b):
            for v in (-1, 1):
                q = p + v * h.r * h.n
                xs.append(q[0]); ys.append(q[1])
    return [min(xs), min(ys), max(xs), max(ys)]


ri = lambda v: int(round(v * E))


def liste(s, rand):
    """ein Bild als Zahlenliste"""
    b = s['bild']
    d = [int(v * E) for v in rand]
    for q in b.stuecke(s['bis'], s['neu']):
        if q[0] == 'H':
            h = b.holz[q[1]]
            if h.art == 'P':
                d += [DISC, ri(h.x), ri(h.y), ri(h.r)]
                continue
            d += [POLE, 'HML'.index(h.art)]
            for p in (h.a + h.r * h.n, h.b + h.r * h.n, h.b - h.r * h.n, h.a - h.r * h.n):
                d += [ri(p[0]), ri(p[1])]
            continue
        _, a, u, w = q
        S = b.seile[a]
        ix = S.proben(u, w)
        farbe = 'ABM'.index(S.art)
        hell = 1 if s['neu'] and u >= s['neu'][a] else 0
        for i in range(0, len(ix) - 1, MAXN - 1):
            t = ix[i:i + MAXN]
            fl = (1 if t[0] == 0 and S.ende[0] else 0) | (2 if t[-1] == s['bis'][a] and (
                S.ende[1] or s['bis'][a] < len(S.p) - 1) else 0)
            Q = np.round(np.column_stack([S.L[t], S.R[t]]) * E).astype(int)
            d += [ROPE, farbe | hell << 2 | fl << 4, len(t)] + list(map(int, Q[0]))
            for D in np.diff(Q, axis=0):
                assert abs(D).max() <= 127, (b.name, D)
                D = [int(v) & 255 for v in D]
                for hi, lo in ((D[0], D[1]), (D[2], D[3])):
                    v = hi << 8 | lo
                    d.append(v - 65536 if v > 32767 else v)
    # Pfeile: an allen Enden (festziehen) oder an der Spitze des losen Endes
    for a, S in enumerate(b.seile):
        e = s['bis'][a]
        if not e:
            continue
        stellen = []
        if s['zug']:
            stellen = [(0, -1), (len(S.p) - 1, 1)]
        elif s['neu'] and e > s['neu'][a] or (e < len(S.p) - 1 and not s['neu']):
            stellen = [(e, 1)]
        for i, v in stellen:
            t = S.t[i] * v
            p0, p1 = S.p[i] + 6 * t, S.p[i] + (30 if s['zug'] else 24) * t
            d += [ARROW] + [ri(z) for z in (*p0, *p1)] + [int(round(z * 1000)) for z in t]
    return d + [END]


def geos(t):
    out = ''
    for c in t:
        if c in UML:
            out += '\\%o' % UML[c]
        elif c == '"':
            out += '\\"'
        else:
            assert ord(c) < 127, c
            out += c
    return out


def main():
    import knoten
    K = knoten.K
    hier = os.path.dirname(os.path.abspath(__file__))
    o = ['/* Erzeugt von tools/gen_knoten.py aus tools/knoten.py - nicht von Hand',
         ' * aendern. Aufbau der Zahlenlisten: siehe gen_knoten.py und kbild.goh.',
         ' * Texte: Name|Name auf zwei Zeilen|auch genannt|Zweck|Achtung|Schritt 1|... */', '',
         '#define NUM_KNOTS    %d' % len(K), '#define MAX_STEPS    %d' % max(len(k['schritte']) for k in K), '']
    gross = 0
    for n, k in enumerate(K):
        P = plan(k)
        # alle Schritte mit demselben Bild gleich gross und an derselben Stelle zeigen
        R = {}
        for s in P:
            r = rahmen(s['bild'])
            if any(q['zug'] and q['bild'] is s['bild'] for q in P):
                for S in s['bild'].seile:
                    for i, v in ((0, -1), (len(S.p) - 1, 1)):
                        p = S.p[i] + 32 * v * S.t[i]
                        r = [min(r[0], p[0] - 6), min(r[1], p[1] - 6), max(r[2], p[0] + 6), max(r[3], p[1] + 6)]
            R[id(s['bild'])] = r
        if n == 3 or k['name'] == 'Prusikknoten':       # verschiedene Bilder, ein Massstab
            q = np.array(list(R.values()))
            g = [*q[:, :2].min(0), *q[:, 2:].max(0)]
            R = {i: g for i in R}
        L = [liste(s, R[id(s['bild'])]) for s in P]
        pos, d = len(L), []
        kopf = []
        for x in L:
            kopf.append(pos + len(d)); d += x
        d = kopf + d
        gross = max(gross, len(d) * 2)
        zwei = knoten.TRENNUNG.get(k['name'], '/'.join(k['name'].rsplit(' ', 1)))
        felder = [k['name'], zwei, k['auch'], k['zweck'], k['achtung']] + [s['text'] for s in P]
        assert all('|' not in x and len(x) < 230 for x in felder)
        o.append('@start Knot%d, data;       /* %s */' % (n, geos(k['name']).replace('\\', '')))
        o.append('@chunk char T%d[] =' % n)
        o += ['    "%s%s"' % (geos(x), '|' if i + 1 < len(felder) else '') for i, x in enumerate(felder)]
        o[-1] += ';'
        o.append('@chunk sword W%d[] = {' % n)
        o += ['    ' + ', '.join(map(str, d[i:i + 14])) + ',' for i in range(0, len(d), 14)]
        o[-1] = o[-1][:-1]
        o += ['};', '@end Knot%d;' % n, '']
    tab = lambda typ, name, v: 'static const %s %s[NUM_KNOTS] = {\n    %s\n};' % (
        typ, name, ',\n    '.join(', '.join(v[i:i + 10]) for i in range(0, len(v), 10)))
    o += [tab('optr', 'knotTexts', ['@T%d' % i for i in range(len(K))]),
          tab('optr', 'knotPictures', ['@W%d' % i for i in range(len(K))]),
          tab('byte', 'knotStepCounts', [str(len(k['schritte'])) for k in K]),
          '/* Art: Feldnummer in StrArten; wer: 1 = Pfadfinder, 2 = Feuerwehr */',
          tab('byte', 'knotCategory', [str(k['art']) for k in K]),
          tab('byte', 'knotAudience', [str(k['wer']) for k in K]),
          tab('byte', 'knotDifficulty', [str(k['stufe']) for k in K]), '']
    open(os.path.join(hier, '..', 'Knotenkunde', 'kdaten.goh'), 'w').write('\n'.join(o))
    print(len(K), 'Knoten, groesster Block', gross, 'Byte, laengster Name', max(len(k['name']) for k in K))


if __name__ == '__main__':
    main()
