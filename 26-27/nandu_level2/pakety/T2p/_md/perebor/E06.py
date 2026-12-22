"""Глава 6: точки в координатах, каждое данное и ответ, единственность решения (AE, AB, AF, AD с шагом 1/4 до 100 см)."""
from fractions import Fraction as F
from math import isqrt
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def d2(p, q): return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
def koren(v):
    n, m = isqrt(v.numerator), isqrt(v.denominator)
    assert n * n == v.numerator and m * m == v.denominator
    return F(n, m)
A = (F(0), F(0)); nashli = []; bez = []
for e4 in range(1, 400):
    e = F(e4, 4)
    for w4 in range(e4 + 1, 401):
        w = F(w4, 4)
        if 5 * e != 4 * (w - e): continue
        for n4 in range(1, 401):
            n = F(n4, 4)
            if 4 * n != 3 * e: continue
            for h4 in range(n4 + 1, 401):
                h = F(h4, 4)
                B, C, D, E, f = (w, F(0)), (w, h), (F(0), h), (e, F(0)), (F(0), n)
                if S(A, E, f) != 216 or 2 * (w + h) != 188: continue
                bez.append((w, h))
                if d2(E, f) != d2(E, B): continue                                         # EF = EB
                if (f[0] - E[0]) * (C[0] - E[0]) + (f[1] - E[1]) * (C[1] - E[1]) != 0: continue   # FE ⊥ EC
                if S(C, E, f) != 750: continue
                P = koren(d2(C, D)) + koren(d2(D, f)) + koren(d2(f, E)) + koren(d2(E, C))
                nashli.append((w, h, e, n, koren(d2(f, E)), koren(d2(E, C)), P, S(C, D, f, E)))
print([tuple(map(str, t)) for t in nashli])
assert bez == [(54, 40)]
assert nashli == [(54, 40, 24, 18, 30, 50, 156, 1344)]
print('ok: единственное решение, P(CDFE) = 156, S(CDFE) = 1344')
