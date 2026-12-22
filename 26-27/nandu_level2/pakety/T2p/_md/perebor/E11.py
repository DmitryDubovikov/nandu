"""Глава 11: координаты, каждое данное и ответ, единственность. M = (0, 0), B = (0, b), C = (0, −b);
A = (−p, q) — любая точка слева от BC (прямой угол НЕ предполагается); b, p, q с шагом 1/2, AM = 3MD, ME = 2EC."""
from fractions import Fraction as F
from math import isqrt
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def d2(P, Q): return (P[0] - Q[0]) ** 2 + (P[1] - Q[1]) ** 2
def koren(v):                                   # точный корень из дроби или None
    v = F(v); n, m = isqrt(v.numerator), isqrt(v.denominator)
    return F(n, m) if n * n == v.numerator and m * m == v.denominator else None
nashli = []
for b2 in range(1, 79):                         # BC < AB + AC = 78
    B, C = (0, F(b2, 2)), (0, F(-b2, 2))
    for p2 in range(1, 79):
        for q2 in range(-78, 79):
            A = (F(-p2, 2), F(q2, 2))
            if d2(A, B) != 39 ** 2 or d2(A, C) != 39 ** 2: continue
            if 39 + 39 + b2 != 108: continue
            AM = koren(d2(A, (0, 0)))
            if AM is None or 39 + F(b2, 2) + AM != 90: continue
            D = (-A[0] / 3, -A[1] / 3)
            E = (0, C[1] * F(2, 3))
            assert d2(A, (0, 0)) == 9 * d2(D, (0, 0)) and d2(E, (0, 0)) == 4 * d2(E, C)
            assert A[0] * B[0] + A[1] * B[1] == 0      # AM ⊥ BC получилось само
            nashli.append((A, B, D, E, S(A, B, C), S(A, B, D, E), S(A, B, D), S(A, E, D)))
print([[str(v) for v in t[4:]] for t in nashli], nashli[0][:4])
assert len(nashli) == 1 and nashli[0][4:] == (540, 600, 360, 240)
print('ok: единственное решение, AM ⊥ BC, S(ABC) = 540, S(ABDE) = 600')
