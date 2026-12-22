"""T2p-O-6: AB и BC с шагом 1/2; равенство треугольников — совпадение наборов трёх сторон (квадраты длин)."""
from math import isqrt
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
nashli = []
d2 = lambda p, q: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
def koren(q):
    n, m = isqrt(q.numerator), isqrt(q.denominator)
    return F(n, m) if n * n == q.numerator and m * m == q.denominator else None
for b2 in range(9, 52):                        # D между A и B, B между D и E
    b = F(b2, 2)
    for h2 in range(1, 63):
        h = F(h2, 2)
        A, B, C, D, E, f = (F(0), F(0)), (b, F(0)), (b, h), (b - 4, F(0)), (F(26), F(0)), (F(26), h)
        if 2 * (26 - b + h) != 62: continue
        if sorted([d2(A, B), d2(B, C), d2(A, C)]) != sorted([d2(D, E), d2(E, f), d2(D, f)]): continue
        g = koren(d2(D, f))
        if g is None or (E[0] - D[0]) + h + g != 60: continue
        nashli.append((b, h, g, 26 + h + (26 - b) + koren(d2(A, C)), S(A, E, f, C)))
print([tuple(map(str, t)) for t in nashli])
assert nashli == [(15, 20, 25, 82, 370)]
print('ok: единственное решение, P(AEFC) = 82, S(AEFC) = 370')
