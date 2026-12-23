"""Глава 1: точки в координатах, каждое данное, промежуточная площадь и ответ; единственность — на разных треугольниках
перебираются все положения P на LM и T на KP с шагом 1/60, масштаб подобран по S(PTM) = 42."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def na(a, b, t):                                        # точка на ab: t — доля пути от a к b
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
figury = [((12, 14), (0, 0), (16, 0)), ((2, 9), (0, 0), (20, 0)), ((-3, 7), (1, 1), (13, -4)), ((30, 5), (0, 0), (11, 2))]
otvety, polozheniya = set(), set()
for K, L, M in figury:
    for i in range(1, 60):
        for j in range(1, 60):
            u, v = F(i, 60), F(j, 60)
            if 1 != 4 * u or 1 != 5 * v: continue       # LM = 4 · LP, KP = 5 · TP
            P = na(L, M, u); T = na(P, K, v)
            q = 42 / S(P, T, M)                         # во сколько раз изменить площади, чтобы S(PTM) = 42
            assert S(K, P, T) == 0 and S(L, P, M) == 0
            assert (M[0] - L[0], M[1] - L[1]) == (4 * (P[0] - L[0]), 4 * (P[1] - L[1]))
            assert (K[0] - P[0], K[1] - P[1]) == (5 * (T[0] - P[0]), 5 * (T[1] - P[1]))
            assert q * S(P, T, M) == 42 and q * S(L, P, T) == 14 and q * S(K, L, T) == 56
            assert S(K, L, T) + S(L, P, T) + S(P, T, M) + S(K, T, M) == S(K, L, M)
            assert S(K, L, M, T) == S(K, L, M) - S(K, T, M)
            polozheniya.add((u, v)); otvety.add((q * S(K, L, T), q * S(K, L, M, T)))
assert len(polozheniya) == 1 and otvety == {(56, 112)}
print('ok: на', len(figury), 'разных треугольниках один ответ: S(KLT) = 56, S(KLMT) = 112')
