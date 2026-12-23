"""Глава 3: точки в координатах, каждое данное, промежуточная площадь и ответ; единственность — на разных треугольниках
перебираются все положения W на QR и U на HR с шагом 1/60, масштаб подобран по S(HQW) = 25."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def na(a, b, t):                                        # точка на ab: t — доля пути от a к b
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
vek = lambda a, b: (b[0] - a[0], b[1] - a[1])
raz = lambda k, v: (k * v[0], k * v[1])
figury = [((11, 12), (0, 0), (18, 0)), ((2, 9), (0, 0), (20, 0)), ((-3, 7), (1, 1), (13, -4)), ((30, 5), (0, 0), (11, 2))]
otvety, polozheniya = set(), set()
for H, Q, R in figury:
    for i in range(1, 60):
        for j in range(1, 60):
            W, U = na(Q, R, F(i, 60)), na(H, R, F(j, 60))
            if vek(W, R) != raz(2, vek(Q, W)) or vek(H, U) != raz(F(2, 5), vek(H, R)): continue
            q = 25 / S(H, Q, W)                         # во сколько раз изменить площади, чтобы S(HQW) = 25
            assert S(Q, W, R) == 0 and S(H, U, R) == 0 and q * S(H, Q, W) == 25
            assert vek(U, R) == raz(F(3, 5), vek(H, R))
            assert q * S(H, W, R) == 50 and q * S(U, W, R) == 30 and q * S(H, W, U) == 20
            assert S(H, Q, W) + S(H, W, U) + S(U, W, R) == S(H, Q, R)
            polozheniya.add((i, j)); otvety.add((q * S(U, W, R), q * S(H, Q, W, U)))
assert len(polozheniya) == 1 and otvety == {(30, 45)}
print('ok: на', len(figury), 'разных треугольниках один ответ: S(UWR) = 30, S(HQWU) = 45')
