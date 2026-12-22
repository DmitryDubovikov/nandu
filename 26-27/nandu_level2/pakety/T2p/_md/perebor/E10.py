"""Глава 10: точки в координатах, каждое данное и ответ, единственность решения (AB, BE с шагом 1/2, F на AE с шагом 1/60)."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
nashli = []
for ab2 in range(1, 150):
    w = F(ab2, 2)
    h = 75 - w                                          # периметр ABCD = 150
    for e2 in range(1, int(2 * h)):
        be = F(e2, 2); ec = h - be
        if w != 2 * ec or 4 * be != 3 * ec: continue
        for k in range(1, 60):
            t = F(k, 60)                                # AF = t · AE
            if 2 * t != 3 * (1 - t): continue
            A, B, C, D, E, f = (0, 0), (w, 0), (w, h), (0, h), (w, be), (t * w, t * be)
            assert 2 * (w + h) == 150 and S(A, E, f) == 0
            assert S(A, B, E) == 300 and S(A, D, E) == 700 and S(A, D, f) == 420
            assert S(B, E, f) + S(D, E, f) + S(C, D, E) == S(B, C, D, f)      # второй способ: сумма кусков
            nashli.append((w, h, S(A, B, f), S(B, C, D, f)))
print([tuple(map(str, q)) for q in nashli])
assert nashli == [(40, 35, 180, 800)]
print('ok: единственное решение, S(ABF) = 180, S(BCDF) = 800')
