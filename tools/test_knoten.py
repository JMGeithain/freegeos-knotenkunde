"""Prueft die gezeichneten Knoten mit Knoteninvarianten (siehe pruefen.py)."""
import numpy as np
import formen as f
from seil import Seil, Holz, Bild, FINE
from pruefen import invariante


def raum(b, mitholz=True):
    """Seile und Stangen als Linienzuege im Raum; Hoehe = Zeichenreihenfolge"""
    n = b.stuecke()
    L = [[] for _ in b.seile]
    H = {}
    for z, q in enumerate(n):
        if q[0] == 'H':
            H[q[1]] = z * 5.0
        else:
            L[q[1]].append((q[2], q[3], z * 5.0))
    S = []
    for a, s in enumerate(b.seile):
        pts = []
        for u, w, z in sorted(L[a]):
            for i in range(u, w + 1, 2):
                pts.append((*s.p[i], z))
        S.append(np.array(pts))
    G = []
    for h, z in H.items():
        o = b.holz[h]
        if o.art == 'P':                           # Pfahl steht senkrecht auf dem Blatt
            G.append(np.array([(o.x, o.y, -900.), (o.x + .3, o.y + .2, 900.), (3000., 77., 900.), (3000., 77., -900.)]))
        else:
            G.append(np.array([(*(o.a - 900 * o.d), z), (*(o.b + 900 * o.d), z), (*(o.b + 900 * o.d), -4000.),
                               (*(o.a - 900 * o.d), -4000.)]))
    return S, G


def zu(p, h=1000.0):
    """Seil oben herum schliessen"""
    return np.vstack([p, [p[-1] + [0, 0, h]], [p[0] + [0, 0, h + 1]]])


def kette(*T):
    """Seile hintereinander zu einem Ring verbinden (oben herum)"""
    out = []
    for i, p in enumerate(T):
        h = 1000.0 + 200 * i
        out += [p, [[*p[-1][:2], h]], [[*T[(i + 1) % len(T)][0][:2], h + 1]]]
    return np.vstack(out)


def inv(b, holz=True):
    S, G = raum(b)
    K = [zu(s, 1000 + 300 * i) for i, s in enumerate(S)] + (G if holz else [])
    r = [invariante(K, e)[0] for e in ([[1] * len(K)] if len(K) == 1 else [[1, 1], [1, 2], [2, 1], [1, 3], [1, -1], [1, -2], [2, -1]])]
    if len(K) == 2:                                # Umlaufsinn der Stange ist beliebig
        r = sorted([sorted(map(str, r[:3])), sorted(map(str, [r[4], r[5], r[6]]))])
    return r, {k: abs(v) for k, v in invariante(K)[1].items()}


ok = True


def soll(name, ist, erwartet):
    global ok
    g = ist == erwartet
    ok &= g
    print('%-48s %s' % (name, 'stimmt' if g else 'FALSCH: %s statt %s' % (ist, erwartet)))


def eins(b, *a):
    return invariante([kette(*a)])


S = lambda b: raum(b)[0]
soll('Ueberhandknoten = Kleeblatt 3_1', inv(f.ueberhand())[0], [(1, -1, 1)])
soll('Achterknoten = 4_1', inv(f.achter())[0], [(1, -3, 1)])
A, B = S(f.kreuzknoten())
p = eins(None, A, B[::-1])
soll('Kreuzknoten = 3_1 # 3_1 (Polynom)', p[0], (1, -2, 3, -2, 1))
kk = f.kreuzknoten()


def kreuzsumme(b):
    """Summe der Kreuzungsvorzeichen, wenn beide Seile zu einem Ring verbunden sind"""
    r = 0
    for (a, i), (c, j) in b.X:
        ta, tc = b.seile[a].t[int(i)] * (1 if a == 0 else -1), b.seile[c].t[int(j)] * (1 if c == 0 else -1)
        r += np.sign(ta[0] * tc[1] - ta[1] * tc[0])
    return abs(int(r))


soll('  spiegelgleiche Haelften (Altweiber waere 6)', kreuzsumme(kk), 0)
soll('  kurze Enden auf derselben Seite', bool(A[-1][1] < 0 and B[-1][1] < 0), True)
soll('Spierenstich ohne Leine = Kleeblatt', invariante([zu(S(f.spierenstich())[1])])[0], (1, -1, 1))
# Palstek: Schotenstek, dessen duennes Ende mit dem langen Schenkel der Bucht verbunden ist
A, B = S(f.schotenstek())
ref = invariante([kette(B, A)])[0]
pal = inv(f.palstek())[0][0]
print('   Palstek geschlossen:', pal)
soll('Palstek = Schotenstek mit verbundenem Auge', pal, ref)
# Mastwurf: Definition ueber zwei gleiche Augen, das zweite hinter das erste
soll('Mastwurf gelegt = Mastwurf gestochen', inv(f.augen_gestapelt(True)), inv(f.mastwurf()))
n = f.zwei_augen(26, True)
fal = f.Bild([Seil(n[0], hoehe=[v if v > 5 else v + 30 for v in n[1]])], [f.Pfahlende(13, 7, 21)], 'falsch gestapelt')
print('   falsch herum gestapelt anders als Mastwurf:', inv(fal) != inv(f.mastwurf()))
# Halbmastwurf: zwei gleiche Augen nebeneinander, wie ein Buch zusammengeklappt:
# der Karabiner geht von hinten durch das eine und von vorn durch das andere Auge
s = zu(S(f.augen_legen())[0])
bar = np.array([(1., 2., -900.), (1.3, 2.2, 700.), (100., 18.3, 700.4), (100.4, 18., -900.), (60., 3000., -901.)])
defi = sorted(sorted(str(invariante([s, bar], e)[0]) for e in E)
              for E in ([[1, 1], [1, 2], [2, 1]], [[1, -1], [1, -2], [2, -1]]))
soll('Halbmastwurf = zusammengeklappte Augen', inv(f.halbmastwurf())[0], defi)
ank = inv(f.ankerstich())
print('   Ankerstich davon verschieden:', ank[0] != defi, ank[1], inv(f.halbmastwurf())[1])
print('ALLES STIMMT' if ok else 'FEHLER')
