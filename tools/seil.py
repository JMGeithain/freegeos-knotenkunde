"""Seilgeometrie: aus Stuetzpunkten und Kreuzungsangaben werden Seilstuecke
in Zeichenreihenfolge (unten zuerst).

Ein Seil ist eine glatte Kurve durch seine Stuetzpunkte. Zu jeder Kreuzung,
in der Reihenfolge entlang des Seils, gehoert ein Buchstabe:
    O / U   hier liegt dieses Seil oben / unten (Kreuzung mit einem Seil)
    F / B   hier laeuft es vorn / hinten am Holz oder Metall vorbei
Bei Buenden ist es bequemer, zu jedem Stuetzpunkt die Hoehe anzugeben
(hoehe=...); die Buchstaben ergeben sich dann daraus.
Passen Zahl oder Angaben nicht zusammen, bricht das Programm ab."""
import math
import numpy as np

W = 10.0                    # Seildicke
DS = 6.0                    # Abstand der Stuetzstellen im fertigen Bild
FINE = 6                    # Zwischenpunkte je DS beim Rechnen


class Fehler(Exception):
    pass


def spline(P):
    """zentripetale Catmull-Rom-Kurve, dazu die Bogenlaenge der Stuetzpunkte"""
    P = np.array(P, float)
    P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out, marks = [], []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1:i + 3]
        t = [0.0]
        for a, b in ((p0, p1), (p1, p2), (p2, p3)):
            t.append(t[-1] + max(np.linalg.norm(b - a), 1e-6) ** 0.5)
        marks.append(len(out))
        for u in np.linspace(t[1], t[2], 40, endpoint=False):
            L = lambda a, b, ta, tb: (a * (tb - u) + b * (u - ta)) / (tb - ta)
            a1, a2, a3 = L(p0, p1, t[0], t[1]), L(p1, p2, t[1], t[2]), L(p2, p3, t[2], t[3])
            b1, b2 = L(a1, a2, t[0], t[2]), L(a2, a3, t[1], t[3])
            out.append(L(b1, b2, t[1], t[2]))
    marks.append(len(out))
    out.append(P[-2])
    out = np.array(out)
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(out, axis=0), axis=1))])
    return out, s, s[marks]


class Seil:
    """art: 'A'/'B' Seil, 'M' Metall. ende: True = freies Ende sichtbar"""

    def __init__(self, punkte, kreuz='', art='A', ende=(False, True), hoehe=None, breite=W):
        self.hoehe = hoehe
        self.art, self.kreuz, self.ende, self.b = art, kreuz.replace(' ', ''), ende, breite
        raw, s, marks = spline(punkte)
        self.setze(raw, s, marks)

    def setze(self, raw, s, marks):
        n = max(2, int(round(s[-1] / DS))) * FINE
        u = np.linspace(0, s[-1], n + 1)
        self.p = np.column_stack([np.interp(u, s, raw[:, k]) for k in (0, 1)])
        self.s = u
        self.len = s[-1]
        self.marks = marks
        t = np.gradient(self.p, axis=0)
        t /= np.linalg.norm(t, axis=1)[:, None] + 1e-12
        self.t = t
        self.nrm = np.column_stack([t[:, 1], -t[:, 0]])
        # Kanten; in engen Boegen reicht die Innenkante nur bis zur Bogenmitte
        dt = np.gradient(t, axis=0)
        kr = (dt * self.nrm).sum(1) / (np.linalg.norm(np.gradient(self.p, axis=0), axis=1) + 1e-9)
        kr = np.convolve(np.pad(kr, 3, mode='edge'), np.ones(7) / 7, 'valid')
        self.eng = np.abs(kr) > 1 / 11.0
        gr = lambda k: np.where(k > 1e-6, 0.92 / np.maximum(k, 1e-6), 1e9)
        h = self.b / 2
        self.L = self.p + np.minimum(h, gr(kr))[:, None] * self.nrm
        self.R = self.p - np.minimum(h, gr(-kr))[:, None] * self.nrm
        if self.hoehe is not None:
            self.z = np.interp(self.s, marks, self.hoehe)

    def proben(self, u, w):
        """Stuetzstellen von u bis w: alle DS, in engen Boegen dichter"""
        out = []
        for i in range(u, w, FINE):
            out.append(i)
            if self.eng[i:i + FINE + 1].any():
                out += [i + 2, i + 4]
        return out + [w]

    def bei(self, k):
        """Stelle (Index) am Stuetzpunkt k; k darf gebrochen sein"""
        if k is None:
            return len(self.p) - 1
        return int(round(np.interp(np.interp(k, range(len(self.marks)), self.marks),
                                   self.s, range(len(self.s))) / FINE)) * FINE


class Holz:
    """Stange von a nach b, halbe Dicke r; art 'H' Holz, 'M' Metall, 'L' Leine"""

    def __init__(self, a, b, r, art='H', z=0):
        self.z = z
        self.a, self.b, self.r, self.art = np.array(a, float), np.array(b, float), r, art
        d = self.b - self.a
        self.L = np.linalg.norm(d)
        self.d = d / self.L
        self.n = np.array([-self.d[1], self.d[0]])


def schnitte(P, Q, same):
    """Kreuzungen zweier Linienzuege als (Index in P, Index in Q)"""
    out = []
    a, b = P[:-1], P[1:]
    c, d = Q[:-1], Q[1:]
    r, q = b - a, d - c
    cr = lambda x, y: x[..., 0] * y[..., 1] - x[..., 1] * y[..., 0]
    den = cr(r[:, None], q[None])
    ac = c[None] - a[:, None]
    with np.errstate(all='ignore'):
        t = cr(ac, q[None]) / den
        u = cr(ac, r[:, None]) / den
    ii, jj = np.where((t >= 0) & (t < 1) & (u >= 0) & (u < 1))
    for i, j in zip(ii, jj):
        if same and j <= i + 1:
            continue
        out.append((i + t[i, j], j + u[i, j]))
    return out


class Bild:
    """Knoten aus Seilen und Stangen; ordnet alle Stuecke nach Hoehe."""

    def __init__(self, seile, holz=(), name=''):
        self.seile, self.holz, self.name = list(seile), list(holz), name
        self.kreuzungen()

    def kreuzungen(self):
        ev = [[] for _ in self.seile]
        X = []
        for a, A in enumerate(self.seile):
            for b in range(a, len(self.seile)):
                B = self.seile[b]
                for i, j in schnitte(A.p, B.p, a == b):
                    k = len(X)
                    X.append([(a, i), (b, j)])
                    ev[a].append((i, 'X', k, 0))
                    ev[b].append((j, 'X', k, 1))
            for h, H in enumerate(self.holz):
                for i, j in schnitte(A.p, np.array([H.a, H.b]), False):
                    ev[a].append((i, 'H', h, 0))
        for a, A in enumerate(self.seile):
            ev[a].sort()
        for a, A in enumerate(self.seile):
            if A.hoehe is None:
                continue
            A.kreuz = ''
            for i, art, k, side in ev[a]:
                zi = np.interp(i, range(len(A.z)), A.z)
                if art == 'H':
                    A.kreuz += 'F' if zi > self.holz[k].z else 'B'
                else:
                    b, j = X[k][1 - side]
                    zj = np.interp(j, range(len(self.seile[b].z)), self.seile[b].z)
                    A.kreuz += 'O' if zi > zj else 'U'
        z = {}
        self.vorn = []
        for a, A in enumerate(self.seile):
            ev[a].sort()
            if len(ev[a]) != len(A.kreuz):
                raise Fehler('%s: Seil %d hat %d Kreuzungen, angegeben %d (%s)\n%s' % (
                    self.name, a, len(ev[a]), len(A.kreuz), A.kreuz,
                    '\n'.join('  %s%d bei (%.0f,%.0f) Punkt %.1f' % (
                        e[1], e[2], *A.p[int(e[0])],
                        np.interp(A.s[int(e[0])], A.marks, range(len(A.marks)))) for e in ev[a])))
            st = {}
            for e, c in zip(ev[a], A.kreuz):
                if (e[1] == 'X') != (c in 'OU'):
                    raise Fehler('%s: Seil %d: %s passt nicht zu %s%d (%.0f,%.0f)' % (
                        self.name, a, c, e[1], e[2], *A.p[int(e[0])]))
                if e[1] == 'X':
                    z.setdefault(e[2], {})[e[3]] = c
                else:
                    st.setdefault(e[2], []).append((e[0], c == 'F'))
            # je Stange: wo liegt das Seil vorn, wo hinten
            v = {}
            for h, H in enumerate(self.holz):
                arr = np.full(len(A.p), -1)
                L = st.get(h, [])
                if A.hoehe is not None:
                    arr = (A.z > H.z).astype(int)
                elif L:
                    dist = np.abs((A.p - H.a) @ H.n)
                    start = 0
                    for m, (i, f) in enumerate(L):
                        end = len(A.p)
                        if m + 1 < len(L) and L[m + 1][1] != f:
                            lo, hi = int(i), int(L[m + 1][0]) + 1
                            end = lo + int(np.argmax(dist[lo:hi + 1]))
                            end = int(round(end / FINE)) * FINE
                            if dist[end] < H.r - 1:
                                raise Fehler('%s: Seil %d wechselt auf dem Holz die Seite (%.0f,%.0f)'
                                             % (self.name, a, *A.p[end]))
                        elif m + 1 < len(L):
                            end = int(L[m + 1][0])
                        arr[start:end] = f
                        start = end
                v[h] = arr
            self.vorn.append(v)
        for k in range(len(X)):
            if sorted(z[k].values()) != ['O', 'U']:
                a, i = X[k][0]
                raise Fehler('%s: Kreuzung (%.0f,%.0f): %s, Seile %s, Punkte %s' % (
                    self.name, *self.seile[a].p[int(i)], z[k], [x[0] for x in X[k]],
                    ['%.1f' % np.interp(self.seile[q].s[int(w)], self.seile[q].marks,
                                        range(len(self.seile[q].marks))) for q, w in X[k]]))
        self.X = [(x[0], x[1]) if z[k][0] == 'O' else (x[1], x[0]) for k, x in enumerate(X)]
        self.ev = ev

    def selbst(self, a, u, w):
        """kreuzt sich Seil a zwischen u und w selbst (oder beinahe)?"""
        r = 2 * FINE
        return any(x[0] == a and y[0] == a and u - r <= x[1] <= w + r and u - r <= y[1] <= w + r
                   for x, y in self.X)

    def stuecke(self, bis=None, neu=None):
        """Liste in Zeichenreihenfolge: ('H', nr) oder ('S', seil, von, nach).
        bis: je Seil das gezeichnete Ende, neu: ab hier hervorheben (Index)"""
        N = [len(A.p) - 1 for A in self.seile]
        bis = bis or N
        parts = []
        for a, A in enumerate(self.seile):
            if bis[a] <= 0:
                continue
            cuts = {0, bis[a]}
            if neu and 0 < neu[a] < bis[a]:
                cuts.add(neu[a])
            es = [e[0] for e in self.ev[a] if e[1] == 'X']
            for u, w in zip(es, es[1:]):
                cuts.add(int(round((u + w) / 2 / FINE)) * FINE)
            for h, arr in self.vorn[a].items():
                for i in range(1, len(arr)):
                    if arr[i] != arr[i - 1]:
                        cuts.add(int(round(i / FINE)) * FINE)
            for h, H in enumerate(self.holz):          # Rand der Stange
                if self.vorn[a][h][0] == -1 and self.vorn[a][h][-1] == -1:
                    continue
                aus = np.abs((A.p - H.a) @ H.n) > H.r + W / 2 + 1
                for i in np.where(aus[1:] != aus[:-1])[0]:
                    cuts.add(int(round(i / FINE)) * FINE)
            c = sorted(x for x in cuts if 0 <= x <= bis[a])
            parts += [('S', a, u, w) for u, w in zip(c, c[1:])]
        hz = [('H', h) for h in range(len(self.holz))]
        nodes = hz + parts
        idx = {n: i for i, n in enumerate(nodes)}
        ueber = [set() for _ in nodes]             # i liegt ueber ...
        for i in range(1, len(hz)):
            ueber[i].add(i - 1)
        weich = []
        for (a, i), (b, j) in self.X:
            r = 1.15 * W / DS * FINE
            for p in parts:
                if p[1] != a or p[3] <= i - r or p[2] >= i + r:
                    continue
                for q in parts:
                    if q[1] != b or q[3] <= j - r or q[2] >= j + r or p == q:
                        continue
                    a_in, b_in = p[2] <= i <= p[3], q[2] <= j <= q[3]
                    if a_in and b_in:
                        ueber[idx[p]].add(idx[q])
                    elif a_in or b_in:             # Nachbarn: nur wenn es geht
                        weich.append((idx[p], idx[q]))
        for p in parts:
            for h, H in enumerate(self.holz):
                arr = self.vorn[p[1]].get(h)
                pts = self.seile[p[1]].p[p[2]:p[3] + 1]
                nah = np.abs((pts - H.a) @ H.n) < H.r + W / 2
                lng = (pts - H.a) @ H.d
                nah &= (lng > -W) & (lng < H.L + W)
                if not nah.any():
                    continue
                f = arr[p[2] + int(np.where(nah)[0][len(np.where(nah)[0]) // 2])]
                if f == -1:
                    continue
                (ueber[idx[p]].add(idx[('H', h)]) if f else ueber[idx[('H', h)]].add(idx[p]))
        def erreichbar(u, v):
            st, seen = [u], set()
            while st:
                x = st.pop()
                if x == v:
                    return True
                if x not in seen:
                    seen.add(x)
                    st += ueber[x]
            return False
        for u, v in weich:
            if not erreichbar(v, u):
                ueber[u].add(v)
        out, done = [], set()
        while len(out) < len(nodes):
            frei = [i for i in range(len(nodes)) if i not in done and ueber[i] <= done]
            if not frei:
                rest = [nodes[i] for i in range(len(nodes)) if i not in done]
                raise Fehler('%s: keine Reihenfolge, Ring aus %s' % (self.name, [
                    (r, ) + tuple(np.round(self.seile[r[1]].p[(r[2] + r[3]) // 2])) if r[0] == 'S' else r
                    for r in rest][:8]))
            # moeglichst am letzten Stueck weitermachen
            last = nodes[out[-1]] if out else None
            best = next((i for i in frei if last and last[0] == 'S' and nodes[i][0] == 'S'
                         and nodes[i][1] == last[1] and nodes[i][2] == last[3]), frei[0])
            out.append(best)
            done.add(best)
        ein = []                                   # Nachbarstuecke zusammenfassen
        for i in out:
            n = nodes[i]
            if ein and n[0] == 'S' and ein[-1][0] == 'S' and ein[-1][1] == n[1] and \
                    ein[-1][3] == n[2] and not (neu and neu[n[1]] == n[2]) and \
                    not self.selbst(n[1], ein[-1][2], n[3]):
                ein[-1] = ('S', n[1], ein[-1][2], n[3])
            else:
                ein.append(n)
        return ein


def parallel(punkte, kreuz, d, mitte=None, **kw):
    """Zwei Straenge im Abstand 2d neben der Mittellinie. Liefert
    (Punkte hin, Punkte zurueck) als feine Punktlisten samt Hoehenangabe."""
    m = Seil(punkte, '')
    step = FINE
    ix = list(range(0, len(m.p), step))
    return m, m.p[ix] + d * m.nrm[ix], m.p[ix] - d * m.nrm[ix]


class Pfahlende(Holz):
    """Pfahl von oben gesehen: runde Scheibe, liegt ueber allem"""

    def __init__(self, x, y, r):
        Holz.__init__(self, (x - 0.01, y), (x + 0.01, y), r, 'P', 99)
        self.x, self.y = x, y
