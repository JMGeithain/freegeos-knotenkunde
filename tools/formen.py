"""Die Seilverlaeufe aller Knoten (Koordinaten: x nach rechts, y nach unten,
ein Seil ist 10 Einheiten dick). Siehe seil.py zu den Buchstaben O U F B."""
import math
import numpy as np
from seil import Seil, Holz, Pfahlende, Bild, FINE, W


def T(P, dreh=0, sx=1.0, sy=None, dx=0, dy=0):
    """Punkte spiegeln/strecken, drehen (Grad), verschieben"""
    sy = sx if sy is None else sy
    c, s = math.cos(math.radians(dreh)), math.sin(math.radians(dreh))
    return [((x * sx) * c - (y * sy) * s + dx, (x * sx) * s + (y * sy) * c + dy) for x, y in P]


def kreis(x, y, r, a0, a1, n=8):
    return [(x + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             y + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def doppel(mitte, codes, d, bis=None, spitze=None, art='A', ende=(False, True)):
    """Doppelt gelegtes Seil laengs der Mittellinie bis Stuetzpunkt bis.
    spitze: Punkte der offenen Schlaufe am Ende statt der engen Bucht"""
    m = Seil(mitte, '')
    b = m.bei(bis)
    M = Bild([Seil(mitte, codes)])
    ev = M.ev[0]
    paar = {}
    for (i, _, k, _) in ev:
        paar.setdefault(k, []).append(i)
    c = ''.join(z for (i, _, k, _), z in zip(ev, codes) if max(paar[k]) < b)
    ix = list(range(0, b + 1, FINE))
    hin = [tuple(q) for q in m.p[ix] + d * m.nrm[ix]]
    her = [tuple(q) for q in (m.p[ix] - d * m.nrm[ix])[::-1]]
    if spitze is None:
        e, t = m.p[b], m.t[b]
        a = math.degrees(math.atan2(*(m.nrm[b][::-1])))
        spitze = []
        for w in range(30, 180, 30):
            w = math.radians(w)
            spitze.append(tuple(e + d * math.cos(w) * m.nrm[b] + d * math.sin(w) * t))
    dop = ''.join(z * 2 for z in c)
    return Seil(hin + spitze + her, dop + dop[::-1], art, ende), len(hin), len(spitze)


# ---------------------------------------------------------------- Grundknoten
UEBERHAND = [(-110, 22), (-40, 22), (10, 18), (42, -8), (30, -42), (0, -52), (-30, -40), (-38, -8),
             (-22, 34), (2, 44), (16, 20), (20, -12), (44, -34), (72, -26), (110, -22)]
UEBERHAND_K = 'UOU OUO'

ACHTER = [(-125, 0), (-70, 0), (-20, 12), (25, 34), (62, 26), (74, 0), (60, -28), (25, -36), (-15, -16),
          (-45, 22), (-72, 36), (-94, 20), (-90, -14), (-62, -34), (-22, -28), (15, -8), (50, 4), (85, 4), (125, 4)]
ACHTER_K = 'UOUOUOUO'


def ueberhand():
    return Bild([Seil(UEBERHAND, UEBERHAND_K)], name='Ueberhand')


def achter():
    return Bild([Seil(ACHTER, ACHTER_K)], name='Achter')


ACHTER2 = T(ACHTER, sx=1.55)


def achter_gelegt(k):
    """k: wie weit die Bucht schon ist; None = fertig mit offener Schlaufe"""
    sp = None
    if k is None:
        sp = [(205, -6), (232, -28), (268, -30), (290, 6), (268, 42), (232, 40), (205, 18)]
    s, n, m = doppel(ACHTER2, ACHTER_K, 6.5, None if k is None else k, sp)
    return Bild([s], name='Achter gelegt')


def achter_gesteckt():
    sp = [(208, -8), (240, -30), (285, -34), (312, 6), (285, 46), (240, 42), (208, 20)]
    s, n, m = doppel(ACHTER2, ACHTER_K, 6.5, None, sp)
    k = s.kreuz
    h = len(k) // 2
    s.kreuz = k[:h] + 'FB' + k[h:]
    b = Bild([s], [Holz((262, -85), (262, 95), 13)], name='Achter gesteckt')
    b.n = (n, m)
    return b


# ------------------------------------------------- Schotenstek und Palstek
# Bucht (Nase rechts, Schenkel links), das andere Seil kommt von rechts
BUCHT = [(-150, 18), (-90, 18), (-30, 18), (22, 22), (56, 0), (22, -22), (-30, -18), (-70, -18), (-105, -18)]


def schotenstek():
    duenn = [(165, 0), (105, 0), (56, 0), (26, -6), (4, -22), (-16, -46), (-44, -48), (-60, -20), (-60, 20),
             (-42, 46), (-14, 44), (4, 20), (16, -4), (30, -24), (46, -52), (60, -78)]
    return Bild([Seil(BUCHT, 'OUOUUO'), Seil(duenn, 'UOOUUOUO', 'B')], name='Schotenstek')


def schotenstek_doppelt():
    bucht = [(-175, 18), (-115, 18), (-30, 18), (30, 24), (68, 0), (30, -24), (-30, -18), (-90, -18), (-128, -18)]
    duenn = [(175, 0), (110, 0), (68, 0), (42, -4), (18, -14), (4, -26), (-10, -46), (-32, -50), (-48, -20), (-48, 20),
             (-32, 46), (-10, 42), (6, 18), (20, -10), (32, -28), (26, -54), (0, -68), (-44, -68), (-72, -26), (-72, 24),
             (-52, 64), (-14, 64), (14, 46), (30, 22), (44, -6), (56, -32), (72, -58), (84, -82)]
    return Bild([Seil(bucht, 'OOUUOUUUOO'), Seil(duenn, 'UOOOUUOUOUUOUO', 'B')], name='Doppelter Schotenstek')


def palstek():
    """stehendes Seil von oben, Auge, grosse Schlaufe, Ende hinten herum"""
    P = [(0, -165), (0, -120), (0, -84), (6, -52), (28, -24), (56, -2), (58, 26), (30, 38), (-30, 38), (-58, 26),
         (-58, -4), (-28, -20), (8, -36), (38, -52), (76, -56), (112, -14), (118, 50), (80, 118), (10, 132), (-40, 104),
         (-34, 66), (-24, 34), (-24, 0), (-28, -44), (-22, -78), (0, -92), (22, -78), (28, -46), (24, 0), (24, 34), (26, 82)]
    return Bild([Seil(P, 'OUUOOUOUUOUOOU')], name='Palstek')


# ----------------------------------------------------------------- Kreuzknoten
def kreuzknoten():
    A = [(-165, 14), (-105, 14), (-58, 12), (-25, 16), (8, 26), (40, 28), (60, 0), (40, -28), (8, -26), (-25, -16),
         (-58, -12), (-100, -22)]
    B = [(-x, y) for x, y in A]
    return Bild([Seil(A, 'OUOOUO'), Seil(B, 'UOUUOU', 'B')], name='Kreuzknoten')


# ---------------------------------------------------- Spierenstich, Fischerknoten
SPIEREN = [(-150, 32), (-90, 32), (-20, 32), (24, 32), (50, 14), (46, -16), (24, -36), (-6, -38), (-30, -24), (-36, 4),
           (-30, 38), (-14, 56), (4, 50), (13, 32), (26, 14), (48, 11), (100, 13)]
SPIEREN_K = 'OUOOUUOU'


def spierenstich():
    linie = Seil([(-160, -4), (0, -4), (130, -4)], 'OU', 'B', (False, False))
    return Bild([linie, Seil(SPIEREN, SPIEREN_K)], name='Spierenstich')


# ------------------------------------------------------------ an der Stange
STANGE = 20                 # halbe Dicke der Stange
O = 34                      # so weit laeuft das Seil am Rand vorbei


def stange(l=-130, r=130, d=STANGE):
    return Holz((l, 0), (r, 0), d)


def halber_schlag():
    P = [(14, -130), (14, -70), (12, -30), (10, 0), (4, O), (-12, O + 4), (-22, 0), (-28, -O), (-20, -O - 8), (-6, -O + 4),
         (4, -14), (26, 8), (60, 9), (100, 9)]
    return Bild([Seil(P, 'OFBUF')], [stange()], 'Halber Schlag')


MAST = [(-14, -140), (-14, -80), (-14, -36), (-14, 0), (-16, O), (-26, O + 6), (-36, O), (-44, 0), (-50, -O), (-42, -O - 9),
        (-30, -O - 2), (0, 0), (30, O + 2), (42, O + 9), (50, O), (44, 0), (36, -O), (26, -O - 6), (16, -O), (14, 0),
        (14, 36), (14, 90)]
MAST_K = 'UFBOFOBFU'


def mastwurf():
    return Bild([Seil(MAST, MAST_K)], [stange()], 'Mastwurf')


def ankerstich(ende=False):
    P = [(-9, 130), (-9, 80), (-9, 42), (-9, 0), (-12, -O), (-24, -O - 6), (-34, -O), (-36, 0), (-34, 32), (-22, 44),
         (0, 46), (22, 44), (34, 32), (36, 0), (34, -O), (24, -O - 6), (12, -O), (9, 0), (9, 42), (9, 80), (9, 130)]
    return Bild([Seil(P, 'UFBOOBFU', ende=(False, ende))], [stange()], 'Ankerstich')


def halbmastwurf():
    P = ankerstich(True).seile[0]
    P.kreuz = 'UFBOUBFO'
    return Bild([P], [Holz((-90, 0), (90, 0), 9, 'M')], 'Halbmastwurf')


# ----------------------------------------------------------- zwei Seile, doppelt
def bandschlinge():
    m = Seil(T(UEBERHAND, sx=1.6), '')
    ix = list(range(0, len(m.p), FINE))
    A = [tuple(q) for q in m.p[ix] + 6.5 * m.nrm[ix]]
    B = [tuple(q) for q in (m.p[ix] - 6.5 * m.nrm[ix])[::-1]]
    k = ''.join(z * 2 for z in UEBERHAND_K.replace(' ', ''))
    return Bild([Seil(A, k), Seil(B, k[::-1], 'B')], name='Bandschlinge')


def fischer():
    B = [(330, 30), (260, 30), (150, 30), (90, 30)] + [(-x, y) for x, y in SPIEREN[2:]]
    A = [(185 - x, 26 - y) for x, y in B]
    return Bild([Seil(A, 'UO' + SPIEREN_K), Seil(B, 'UO' + SPIEREN_K, 'B')], name='Fischer')


# ------------------------------------------------------------- Zimmermannsschlag
def zimmermann():
    r = 34
    a, e = np.array([-52., 50.]), np.array([34., -56.])     # vorderer Strang
    d = (e - a) / np.linalg.norm(e - a)
    n = np.array([-d[1], d[0]])
    P = [(96, -170), (82, -120), (72, -78), (58, -40), (20, 10), (-24, 52), (-44, 62), tuple(a), tuple((a + e) / 2),
         tuple(e), (50, -78), (66, -96), (92, -108), (108, -92), (98, -76), (76, -68), (52, -64)]
    z = [3, 3, 3, -5, -5, -5, 0, 2, 2, 2, 3, 6, 6, 0, 0, 0, 3]
    for k in range(4, 31):                                  # drei Toerns als Schraube
        w = k * math.pi / 4
        P.append(tuple(e - d * (k * 3.9 - 8) + n * 10 * math.sin(w)))
        z.append(2 - 3 * math.cos(w))
    P.append(tuple(np.array(P[-1]) - d * 18))
    z.append(z[-1])
    return Bild([Seil(P, hoehe=z)], [Holz((-150, 0), (150, 0), r)], 'Zimmermannsschlag')


# ------------------------------------------------- Rundtoern, Prusik, Zeltspanner
def rundtoern():
    P = [(0, 215), (0, 150), (0, 60), (0, 0), (2, -30), (9, -36), (16, -30), (19, 0), (21, 30), (28, 37), (35, 30),
         (38, 0), (40, -30), (47, -36), (54, -30), (57, 0), (56, 40), (44, 62)]
    z = [0, 0, 1, 1, 1, 0, -1, -1, -1, 0, 1, 1, 1, 0, -1, -1, 0, 0]
    zm = {'F': 3, 'B': -3}
    mast = [(-14, -26, 2), (-14, 0, 2), (-17, 18, 1), (-28, 23, 0), (-40, 18, -2), (-46, 0, -3), (-50, -18, -1),
            (-42, -25, 1), (-30, -18, 4), (0, 0, 4), (30, 18, 4), (42, 25, 1), (50, 18, -1), (46, 0, -3), (38, -18, -1),
            (27, -24, 0), (16, -18, 2), (14, 0, 2), (14, 26, 2), (14, 62, 2)]
    P += [(-v, 108 + u) for u, v, _ in mast]
    z += [q for _, _, q in mast]
    return Bild([Seil(P, hoehe=z)], [Holz((-90, 0), (120, 0), 18)], 'Rundtoern')


def wendel(x0, schritt, n, r, z=1, y0=0):
    """n vordere Straenge nebeneinander; beginnt unten vorn bei x0, endet hinten unten"""
    P, Z = [], []
    s = schritt
    for k in range(n):
        x = x0 + k * s
        P += [(x, y0 + r - 4), (x, y0), (x, y0 - r + 2), (x + s * .25, y0 - r - 5), (x + s * .5, y0 - r + 2), (x + s * .6, y0),
              (x + s * .6, y0 + r - 2), (x + s * .8, y0 + r + 5)]
        Z += [z, z, z, 0, -z, -z, -z, 0]
    return P[:-1], Z[:-1]


def prusik(n=3, bruecke=True):
    P, Z = wendel(-7, -13, n, 17)
    P = [(-7, 150), (-7, 90), (-7, 44)] + P
    Z = [1, 1, 1] + Z
    x, y = P[-1]
    P += [(x - 1, 30), (x + 12, 44), (0, 47)]
    Z += [1, 2, 3]
    Q = [(-u, v) for u, v in P[-2::-1]]
    P += Q
    Z += Z[-2::-1]
    return Bild([Seil(P, hoehe=Z, art='B', ende=(False, False))], [Holz((-140, 0), (140, 0), 11, 'L')], 'Prusik')


ROLL = [(-10, -70, 2), (-10, -20, 2), (-10, 0, 2), (-13, 18, 1), (-28, 24, 0), (-46, 20, -2), (-60, 0, -3), (-72, -18, -1),
        (-66, -26, 1), (-54, -19, 5), (-26, 0, 5), (2, 19, 5), (13, 25, 1), (16, 16, -2), (-14, -1, -3), (-44, -17, -2),
        (-42, -26, 1), (-29, -19, 6), (8, 0, 6), (46, 19, 6), (60, 25, 1), (64, 16, -1), (50, -1, -3), (42, -18, -1),
        (34, -24, 0), (27, -18, 2), (26, 0, 2), (26, 28, 2), (28, 64, 2)]


def zeltspanner():
    P = [(-190, 0), (-120, 0), (60, 0), (140, 0), (172, 6), (184, 30), (172, 56), (140, 66), (60, 70), (10, 74)]
    z = [0, 0, 0, 1, 1, 0, -1, -1, 0, 0]
    P += [(-30 - u, -v) for u, v, _ in ROLL[1:]]
    z += [q for _, _, q in ROLL[1:]]
    return Bild([Seil(P, hoehe=z)], [Holz((156, -34), (156, 110), 9)], 'Zeltspannknoten')


# ------------------------------------------------------------------------ Buende
def mast3(dreh, dx, dy, r, spiegel=1):
    """Mastwurf als Punkte mit Hoehe; r = halbe Dicke des Holzes"""
    q = r + 13
    M = [(-13, -q - 14, 2), (-13, 0, 2), (-15, q, 1), (-25, q + 5, 0), (-35, q, -1), (-40, 0, -9), (-46, -q, -1), (-38, -q - 7, 1),
         (-28, -q, 4), (0, 0, 4), (28, q, 4), (38, q + 7, 1), (46, q, -1), (40, 0, -9), (34, -q, -1), (24, -q - 5, 0), (15, -q, 1),
         (13, 0, 2), (13, q + 2, 2)]
    P = T([(u, v * spiegel) for u, v, _ in M], dreh, 1, None, dx, dy)
    return P, [z for _, _, z in M]


def runde(a, z_seite, z_oben, r=9):
    """eine Runde, unten rechts beginnend, gegen den Uhrzeiger; a = halbe Seite"""
    P = [(a, a - 14), (a, 0), (a, -a + 14), (a - 5, -a + 3), (a - 17, -a), (0, -a - 1), (-a + 17, -a), (-a + 5, -a + 3), (-a, -a + 14),
         (-a, 0), (-a, a - 14), (-a + 5, a - 3), (-a + 17, a), (0, a + 5), (a + 2, a + 8), (a + 9, a)]
    s, o = z_seite, z_oben
    m = (s + o) / 2
    return P, [s, s, s, m, o, o, o, m, s, s, s, m, o, o, o, m]


def kreuzbund():
    r = 21
    H = [Holz((0, -140), (0, 235), r, z=0), Holz((-150, 0), (215, 0), r, z=20)]
    P, z = mast3(-90, 0, 168, r)
    P = P + [(46, 140), (44, 90), (38, 50)]
    z = z + [2, 10, 24]
    marks = [len(P)]
    for k in range(3):
        p, q = runde(32 + 11.5 * k, 25, -10)
        P += p; z += q
        marks.append(len(P))
    for k in range(3, 5):
        p, q = runde(32 + 11.5 * k, 10, 10)
        P += p; z += q
        marks.append(len(P))
    p, q = mast3(0, 160, 0, r, -1)
    P += [(100, 62)] + p + [(173, -62)]
    z += [22] + [20 + v if v > 0 else 20 + v for v in q] + [22]
    b = Bild([Seil(P, hoehe=z)], H, 'Kreuzbund')
    b.marks = marks
    return b


def diagonalbund():
    H = [Holz((-150, 105), (150, -105), 19, z=0), Holz((-150, -105), (150, 105), 19, z=10)]
    P, z = [], []
    q = 42
    marks = []
    P += [(-60, 60), (-30, 56)]; z += [30, 30]
    for k in range(3):
        x = -13.3 + 13 * k
        P += [(x, 26), (x, 0.3), (x, -30), (x + 3, -q), (x + 6, -30), (x + 7, 0), (x + 7, 30), (x + 10, q)]
        z += [30, 30, 30, 5, -20, -20, -20, 5]
    marks.append(len(P))
    P += [(40, 52), (58, 34), (58, 17)]; z += [20, 5, 0]
    for k in range(3):
        y = 13.4 - 13 * k
        P += [(40, y), (0.4, y), (-40, y), (-55, y - 3), (-40, y - 6), (0, y - 7), (40, y - 7), (55, y - 10)]
        z += [40, 40, 40, 5, -30, -30, -30, 5]
    marks.append(len(P))
    b = Bild([Seil(P[:-1], hoehe=z[:-1])], H, 'Diagonalbund')
    b.marks = marks
    return b


def parallelbund():
    r = 17
    H = [Holz((-190, -18), (120, -18), r, z=0), Holz((-120, 18), (190, 18), r, z=0)]
    P, z = [(-110, 74), (-84, 66)], [2, 2]
    marks = []
    for k in range(7):
        x = -66 + 19 * k
        P += [(x, 34), (x, 0), (x, -34), (x + 4.5, -45), (x + 9, -34), (x + 10, 0), (x + 11, 34), (x + 15, 45)]
        z += [5, 5, 5, 0, -9, -9, -9, 0]
        marks.append(len(P))
    P += [(74, 40), (82, 16), (76, 2)]
    z += [3, 4, 8]
    for k in range(2):
        y = 6 - 12 * k
        P += [(60, y), (0, y), (-66, y), (-82, y - 1), (-66, y - 3), (0, y - 5), (62, y - 8), (80, y - 10)]
        z += [12, 12, 12, -2, -20, -20, -20, 0]
        marks.append(len(P))
    b = Bild([Seil(P[:-1], hoehe=z[:-1])], H, 'Parallelbund')
    b.marks = marks
    return b


# ------------------------------------------------------------ gelegte Varianten
def auge(x, y, r=34, z0=0, z1=2):
    """ein Auge: Seil kommt unten von links, laeuft links herum und geht unten
    nach rechts weiter; das auslaufende Seil liegt oben"""
    P = [(x - r * .5, y + r * .98)] + kreis(x, y, r, 80, -190, 9) + [(x - r * .45, y + r * 1.02), (x + r * .3, y + r * 1.5)]
    n = len(P) - 1
    return P, [z0 + (z1 - z0) * i / n for i in range(n + 1)]


def zwei_augen(abstand=100, unten=False):
    """zwei gleiche Augen nebeneinander; unten: das rechte liegt hinter dem linken"""
    r = 46 if unten else 34
    p, z = auge(0, 0, r, z0=10 if unten else 0, z1=12 if unten else 2)
    q, w = auge(abstand, 16, r, z0=0, z1=2)
    if unten:
        # der Verbindungsstrang taucht gleich hinter das zweite Auge ab
        p, z, q, w = p[:-1] + [(-2, 63)], z[:-1] + [0], q[1:], w[1:]
    return [(-130, 36 if not unten else 47), (-70, 36 if not unten else 47)] + p + q + [(abstand + 90, 62 if not unten else 88), (abstand + 140, 62 if not unten else 88)], \
        [z[0]] * 2 + z + w + [w[-1]] * 2, len(p) + 2


def augen_legen():
    P, z, n = zwei_augen()
    b = Bild([Seil(P, hoehe=z)], name='Zwei Augen')
    b.n = n
    return b


def augen_gestapelt(pfahl=False):
    P, z, n = zwei_augen(26, True)
    return Bild([Seil(P, hoehe=z)], [Pfahlende(13, 7, 21)] if pfahl else [], 'Augen uebereinander')


def anker_bucht():
    """Ankerstich, Anfang: Bucht hinter der Stange herunter"""
    P = [(-10, 130), (-10, 60), (-10, 0), (-11, -30), (-20, -39), (-29, -30), (-30, 0), (-30, 60), (-24, 88), (0, 100)]
    z = [2, 2, 2, 2, 0, -2, -2, -2, -2, -2]
    P += [(-x, y) for x, y in P[-2::-1]]
    z += z[-2::-1]
    return Bild([Seil(P, hoehe=z, ende=(False, False))], [stange()], 'Bucht hinter der Stange')


# ----------------------------------------------------------------- Grundbegriffe
def begriff_enden():
    return Bild([Seil([(-140, 10), (-70, -8), (0, 8), (70, -8), (140, 4)])], name='Enden')


def begriff_bucht():
    return Bild([Seil([(-130, 24), (-50, 26), (30, 28), (62, 0), (30, -28), (-20, -26), (-60, -24)])], name='Bucht')


def begriff_auge():
    p, z = auge(0, 0)
    return Bild([Seil([(-130, 36), (-70, 36)] + p + [(80, 56), (120, 56)], hoehe=[0, 0] + z + [2, 2])], name='Auge')


def begriff_toern():
    P = [(-14, 120), (-14, 60), (-14, 0), (-11, -30), (-3, -38), (5, -30), (6, 0), (7, 30), (14, 38), (22, 30), (24, 0),
         (27, -30), (36, -38), (45, -30), (46, 0), (46, 60), (46, 100)]
    z = [2, 2, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -2, -2]
    return Bild([Seil(P, hoehe=z)], [stange()], 'Rundtoern')
