"""T2p-O-5: BC, BE, CF с шагом 1/2 до 100; каждое данное и ответ по координатам."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
nashli = []
A, B = (0, 0), (10, 0)
for h2 in range(1, 201):
    h = F(h2, 2); C = (10, h)
    if S(A, B, C) != 80: continue
    for w2 in range(1, 201):
        w = F(w2, 2); D, E = (10 + w, h), (10 + w, 0)
        if S(B, C, D, E) != 208: continue
        for v2 in range(1, 201):
            f = (10, h + F(v2, 2))
            if S(C, D, f) == 78:
                nashli.append((h, w, F(v2, 2), 2 * (h + w), S(A, B, f)))
print([tuple(map(str, t)) for t in nashli])
assert nashli == [(16, 13, 12, 58, 140)]
print('ok: единственное решение, P(BCDE) = 58, S(ABF) = 140')
