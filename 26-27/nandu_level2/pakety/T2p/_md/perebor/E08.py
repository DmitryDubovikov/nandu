"""Глава 8: точки в координатах, каждое данное и ответ, единственность решения (длины с шагом 1/2, до 60 и 80 см)."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
R = [F(i, 2) for i in range(1, 161)]
# пример 1: свободны AB, BC, BE, DF
n1 = []
for w in R[:120]:
    for h in R[:120]:
        if w != 2 * h: continue
        for e in R[:120]:
            if w != 3 * e: continue
            for d in R:
                A, B, C, D, E, f = (0, 0), (w, 0), (w, h), (0, h), (w + e, 0), (0, h + d)
                if S(D, C, f) == 4 * S(B, C, E) and S(A, B, C, f) == 270:
                    n1.append((w, h, e, d, h + d, S(A, E, C, f)))
print([tuple(map(str, t)) for t in n1])
assert n1 == [(18, 9, 6, 12, 21, 297)]
# пример 2: свободны AB, BC, AG, DH
n2 = []
for w in R:
    for h in R:
        if 3 * w != 7 * h: continue
        for q in R:
            if w - q != 6 * q: continue
            for d in R:
                A, B, C, D, E, G = (0, 0), (w, 0), (w, h), (q, h + d), (0, h), (q, 0)
                if S(A, B, C, D, E) == 4 * S(C, D, E) and S(G, B, D) == 375:
                    n2.append((w, h, q, d, h + d, S(A, B, C, D, E)))
print([tuple(map(str, t)) for t in n2])
assert n2 == [(35, 15, 5, 10, 25, 700)]
print('ok: единственные решения; пример 1: AF = 21, S(AECF) = 297; пример 2: DG = 25, S(ABCDE) = 700')
