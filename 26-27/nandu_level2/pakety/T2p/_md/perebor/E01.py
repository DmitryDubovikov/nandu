"""Глава 1: точки в координатах, каждое данное и ответ, единственность решения (AB, BC с шагом 1/2 до 100 см)."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
nashli = []
for ab2 in range(1, 201):
    for bc2 in range(1, 201):
        w, h = F(ab2, 2), F(bc2, 2)
        if 4 * w != 5 * h: continue
        for e10 in range(1, 10 * ab2 // 2):            # AE с шагом 1/10
            e = F(e10, 10)
            if e != 4 * (w - e): continue
            for d6 in range(1, 3 * ab2):               # DF с шагом 1/6
                d = F(d6, 6)
                if d != 2 * (w - d): continue
                A, B, C, D, E, f, G = (0, 0), (w, 0), (w, h), (0, h), (e, 0), (d, h), (w, h / 2)
                if S(E, B, G) == 81:
                    nashli.append((w, h, 2 * (w + h), S(f, C, G)))
print([tuple(map(str, t)) for t in nashli])
assert nashli == [(45, 36, 162, 135)]
print('ok: единственное решение, P(ABCD) = 162, S(FCG) = 135')
