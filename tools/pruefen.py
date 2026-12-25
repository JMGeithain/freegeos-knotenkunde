"""Knoteninvarianten: Alexander-Polynom und Verschlingungszahl geschlossener
Kurven im Raum. Damit wird geprueft, ob ein gezeichneter Knoten der ist, der
er sein soll. Rechnet modulo einer Primzahl."""
import numpy as np

P = 1000003


def rot(seed):
    q, _ = np.linalg.qr(np.random.default_rng(seed).normal(size=(3, 3)))
    if np.linalg.det(q) < 0:
        q[:, 0] *= -1
    return q


def kreuzungen(K):
    segs = [(c, i) for c, k in enumerate(K) for i in range(len(k))]
    A = np.array([K[c][i] for c, i in segs])
    B = np.array([K[c][(i + 1) % len(K[c])] for c, i in segs])
    n = len(segs)
    out = []
    r = B - A
    for i in range(n - 1):
        q = r[i + 1:]
        den = r[i, 0] * q[:, 1] - r[i, 1] * q[:, 0]
        ac = A[i + 1:] - A[i]
        with np.errstate(all='ignore'):
            t = (ac[:, 0] * q[:, 1] - ac[:, 1] * q[:, 0]) / den
            u = (ac[:, 0] * r[i, 1] - ac[:, 1] * r[i, 0]) / den
        for j in np.where((t > 0) & (t < 1) & (u > 0) & (u < 1))[0]:
            J = i + 1 + j
            zi = A[i, 2] + t[j] * r[i, 2]
            zj = A[J, 2] + u[j] * r[J, 2]
            if abs(zi - zj) < 1e-9:
                continue
            s = 1 if den[j] > 0 else -1
            if zi > zj:
                out.append(((segs[i], t[j]), (segs[J], u[j]), s))
            else:
                out.append(((segs[J], u[j]), (segs[i], t[j]), -s))
    return out


def det(M):
    M = [list(map(int, r)) for r in M]
    n, d = len(M), 1
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] % P), None)
        if p is None:
            return 0
        if p != c:
            M[c], M[p] = M[p], M[c]
            d = -d
        d = d * M[c][c] % P
        inv = pow(M[c][c], P - 2, P)
        for r in range(c + 1, n):
            f = M[r][c] * inv % P
            if f:
                M[r] = [(x - f * y) % P for x, y in zip(M[r], M[c])]
    return d % P


def invariante(K, exps=None, seed=3):
    """(Polynom, Verschlingungszahlen, Windung). exps: Exponent von t je Kurve"""
    R = rot(seed)
    K = [np.array(k, float) @ R.T for k in K]
    X = kreuzungen(K)
    exps = exps or [1] * len(K)
    under = [[] for _ in K]
    for x, (o, u, s) in enumerate(X):
        under[u[0][0]].append((u[0][1] + u[1], x))
    arcs, base = {}, []
    n = 0
    for c in range(len(K)):
        under[c].sort()
        base.append(n)
        n += max(1, len(under[c]))

    def arc(c, pos):
        k = sum(1 for v, _ in under[c] if v < pos)
        return base[c] + k % max(1, len(under[c]))
    lk = {}
    writhe = 0
    rows = []
    for x, (o, u, s) in enumerate(X):
        co, cu = o[0][0], u[0][0]
        if co == cu:
            writhe += s
        else:
            lk[tuple(sorted((co, cu)))] = lk.get(tuple(sorted((co, cu))), 0) + s
        k = [i for i, (v, y) in enumerate(under[cu]) if y == x][0]
        a_in = base[cu] + k
        a_out = base[cu] + (k + 1) % len(under[cu])
        rows.append((arc(co, o[0][1] + o[1]), a_in, a_out, s, exps[co], exps[cu]))
    heb = sum(-e for r in rows for e in r[4:] if e < 0)     # negative Exponenten ausgleichen
    deg = sum(abs(e) for r in rows for e in r[4:]) + 2
    if len(rows) < 1 or n != len(rows):
        pol = None                                  # unverschlungen
    else:
        ts = list(range(2, deg + 4))
        vals = []
        for t in ts:
            M = np.zeros((len(rows), n), dtype=object)
            for i, (o, a, b, s, eo, eu) in enumerate(rows):
                T = lambda e: pow(t, e % (P - 1), P)
                if s < 0:
                    a, b = b, a
                # b = o a o^-1 : (1-x_u) o + x_o a - b
                M[i][o] += 1 - T(eu)
                M[i][a] += T(eo)
                M[i][b] -= 1
            m = [[v % P for v in r[1:]] for r in M[1:]]
            d = (det(m) if len(m) else 1) * pow(t, heb, P) % P
            vals.append(d * pow((pow(t, abs(exps[0]), P) - 1) % P, P - 2, P) % P if len(K) > 1 else d)
        pol = interp(ts, vals)
    return pol, {k: v // 2 for k, v in lk.items()}, writhe


def interp(xs, ys):
    n = len(xs)
    c = [0] * n
    dd = list(ys)
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            dd[i] = (dd[i] - dd[i - 1]) * pow(xs[i] - xs[i - j], P - 2, P) % P
    for i in range(n - 1, -1, -1):
        c = [((c[k - 1] if k else 0) - xs[i] * c[k]) % P for k in range(n)]
        c[0] = (c[0] + dd[i]) % P
    while c and c[-1] == 0:
        c.pop()
    while c and c[0] == 0:
        c.pop(0)
    c = [v if v < P // 2 else v - P for v in c]
    if c and c[0] < 0:
        c = [-v for v in c]
    return min(tuple(c), tuple(reversed(c)) if not c or c[-1] > 0 else tuple(-v for v in reversed(c))) if c else ()


if __name__ == '__main__':
    t = np.linspace(0, 2 * np.pi, 80, endpoint=False)
    tref = np.column_stack([np.sin(t) + 2 * np.sin(2 * t), np.cos(t) - 2 * np.cos(2 * t), -np.sin(3 * t)])
    acht = np.column_stack([(2 + np.cos(2 * t)) * np.cos(3 * t), (2 + np.cos(2 * t)) * np.sin(3 * t), np.sin(4 * t)])
    print(invariante([tref]), invariante([acht]), invariante([tref], seed=9))
    ring = lambda x: np.column_stack([np.cos(t) + x, np.sin(t), 0 * t])
    r2 = np.column_stack([np.cos(t) + 1, 0 * t, np.sin(t)])
    print('Hopf', invariante([ring(0), r2]), 'getrennt', invariante([ring(0), r2 + [5, .1, 0]]))
