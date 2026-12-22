"""T2p-50-2: точки в координатах, каждое данное и каждый ответ; единственность — RF, PR, QT, PT с шагом 1/2 см.

Без данного «убрать» проверяется в средствах ребёнка (равенства длин, без теоремы Пифагора)."""
from fractions import Fraction as F
from math import isqrt
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def d(p, q):
    n = F((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)
    a, b = isqrt(n.numerator), isqrt(n.denominator)
    assert a * a == n.numerator and b * b == n.denominator, 'длина не рациональная'
    return F(a, b)
def Per(*p): return sum(d(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))
def skal(v, p, q): return (p[0] - v[0]) * (q[0] - v[0]) + (p[1] - v[1]) * (q[1] - v[1])

P, Q, R, f, E = (F(0), F(52)), (F(-480, 13), F(200, 13)), (F(0), F(0)), (F(26), F(0)), (F(26), F(52))
T = ((Q[0] + R[0]) / 2, (Q[1] + R[1]) / 2)
assert d(P, Q) == d(P, R) == 2 * d(R, f)
assert (f[0] - R[0], f[1] - R[1]) == (E[0] - P[0], E[1] - P[1]) and skal(P, R, E) == 0      # PRFE — прямоугольник
assert skal(T, P, R) == 0                                                                  # PT ⊥ QR
assert (Per(P, Q, T), Per(P, Q, R, f, E), Per(P, R, f, E)) == (120, 196, 156)
assert (Per(P, Q, R), S(P, Q, R), S(P, T, R, E)) == (144, 960, 1156)

# длины в половинах сантиметра: rf, pr = pq, qt = tr, pt; каждое данное можно снять
def otvety(bez=None):
    out = set()
    for rf in range(1, 160):
        for pr in ([2 * rf] if bez != 'PR = 2RF' else range(1, 160)):
            if bez != 'P(PRFE)' and 2 * (pr + rf) != 312: continue
            for qt in range(1, 160):
                if bez != 'P(PQRFE)' and 2 * pr + 2 * rf + 2 * qt != 392: continue
                for pt in ([240 - pr - qt] if bez != 'P(PQT)' else range(1, 160)):
                    if pt > 0:
                        out.add((F(2 * pr + 2 * qt, 2), F(qt * pt, 4), F(qt * pt, 8) + F(pr * rf, 8)))
    return out
assert otvety() == {(144, 960, 1156)}
for b in ('PR = 2RF', 'P(PRFE)', 'P(PQRFE)', 'P(PQT)'): assert len(otvety(b)) > 1, b
print('ok: единственное решение, P(PQR) = 144, S(PQR) = 960, S(PTRE) = 1156; каждое данное о длинах нужно')
