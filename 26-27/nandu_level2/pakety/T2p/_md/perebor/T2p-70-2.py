"""T2p-70-2: точки в координатах, каждое данное и ответ, единственность (AB и CF с шагом 1/2 до 60 см)."""
from fractions import Fraction as F
from math import dist, isclose
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def P(*p):
    return sum(dist(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))
eq = lambda u, v: isclose(u, v, abs_tol=1e-9)
def tochki(ab, h):
    ek = ab * 3 / 4                                   # 3AB = 4EK
    c = ab + ek + h                                   # EF = EK + KF, KF = CF = h
    return dict(A=(F(0), F(0)), B=(ab, F(0)), C=(c, F(0)), E=(ab, h), F=(c, h), K=(ab + ek, h), G=(c, h + ab))
nashli = []
for a2 in range(1, 121):
    for h2 in range(1, 121):
        T = tochki(F(a2, 2), F(h2, 2))
        p = lambda s: [T[q] for q in s]
        if eq(P(*p('ABE')), 48) and eq(P(*p('BCFE')), 82) and eq(P(*p('AEFC')), 98):
            nashli.append((T, round(P(*p('AEKGC')), 9), S(*p('AEKGC')), S(*p('BKGC'))))
assert len(nashli) == 1
T, a, b, v = nashli[0]
d = lambda s: dist(T[s[0]], T[s[1]])
assert eq(d('KF'), d('CF')) and eq(d('FG'), d('AB')) and eq(3 * d('AB'), 4 * d('EK'))
assert T['A'][0] < T['B'][0] < T['C'][0] and T['E'][0] < T['K'][0] < T['F'][0] and T['C'][1] < T['F'][1] < T['G'][1]
assert (d('AB'), d('BE'), d('AE'), d('KG'), d('EK'), d('BC'), d('GC'), d('AC')) == (12, 16, 20, 20, 9, 25, 28, 37)
assert (a, b, v) == (114, 592, 424)
# без теоремы Пифагора: три периметра — линейные уравнения на x, h, v, решение одно
lin = [(x2, h2, v2) for x2 in range(1, 100) for h2 in range(1, 100) for v2 in range(1, 100)      # половины см
       if 4 * x2 + h2 + v2 == 96 and 6 * x2 + 4 * h2 == 164 and 10 * x2 + 3 * h2 + v2 == 196]
assert lin == [(6, 32, 40)], lin
print('ok: единственное решение, P(AEKGC) = 114, S(AEKGC) = 592, S(BKGC) = 424')
