"""T2-70-1: длины AB, BE, BG, EK, FK свободны, шаг 1/2 см; каждое данное и ответ — по координатам вершин."""
from itertools import product
from math import sqrt, dist, isclose
def P(*p): return sum(dist(p[i], p[i - 1]) for i in range(len(p)))
def S(*p): return abs(sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p)))) / 2
eq = lambda u, v: isclose(u, v, abs_tol=1e-9)
IMENA = ['CG = 6', 'EK = FK', 'EK = EF + 3', 'P(AEFGCD) = 92', 'P(BEKFG) = 64']
sh = [i / 2 for i in range(1, 81)]

def tochki(s, w, h, p, q):
    """s = AB, w = BE, h = BG, p = EK, q = FK; None, если такой фигуры нет."""
    if not (h < s and abs(p - q) < h < p + q): return None
    ky = (p * p - q * q + h * h) / (2 * h)
    kx = sqrt(p * p - ky * ky)
    return dict(A=(0, 0), B=(s, 0), C=(s, s), D=(0, s), E=(s + w, 0), F=(s + w, h), G=(s, h), K=(s + w + kx, ky))

def dannye(t):
    g = lambda z: [t[c] for c in z]
    EK, FK, EF = dist(*g('EK')), dist(*g('FK')), dist(*g('EF'))
    return [eq(dist(*g('CG')), 6), eq(EK, FK), eq(EK, EF + 3), eq(P(*g('AEFGCD')), 92), eq(P(*g('BEKFG')), 64)]

def otvety(t):
    g = lambda z: [t[c] for c in z]
    assert eq(S(*g('AEFGCD')), S(*g('ABCD')) + S(*g('BEFG')))
    return tuple(round(v, 6) for v in (P(*g('ABCD')), P(*g('AEKFGCD')), S(*g('AEFGCD'))))

def iskat(bez=None):
    """Все наборы длин, где верны все данные (кроме данного номер bez); отсев до построения точек — только ради скорости."""
    est = lambda i: i != bez
    out = {}
    for s, h in product(sh, sh):
        if h >= s or (est(0) and s - h != 6): continue
        for w in sh:
            if est(3) and 2 * (s + w + s) != 92: continue
            for p in ([h + 3] if est(2) else sh):
                for q in ([p] if est(1) else sh):
                    if est(4) and 2 * w + p + q + h != 64: continue
                    t = tochki(s, w, h, p, q)
                    if t and all(d for i, d in enumerate(dannye(t)) if est(i)): out[(s, w, h, p, q)] = otvety(t)
    return out

r = iskat(); print(r)
assert r == {(16, 14, 10, 13, 13): (64, 108, 396)}
t = tochki(16, 14, 10, 13, 13)
assert t == dict(A=(0, 0), B=(16, 0), C=(16, 16), D=(0, 16), E=(30, 0), F=(30, 10), G=(16, 10), K=(42, 5))
assert 92 + (10 + 13 + 13) - 2 * 10 == 108      # сборка б): P(AEFGCD) + P(EFK) − 2 · EF
assert 2 * 2 - 1 * 3 != 0                       # определитель 2x + w = 34, 3x + 2w = 58: единственность и вне сетки
for i, n in enumerate(IMENA):                   # лишних данных нет: без любого из них ответов несколько
    k = len(set(iskat(i).values())); print('без', n, '— разных ответов', k); assert k > 1
print('ok: единственное решение, P(ABCD) = 64, P(AEKFGCD) = 108, S(AEFGCD) = 396')
