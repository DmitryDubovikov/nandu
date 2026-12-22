"""T2p-O-7: AB, AC с шагом 1/2, AD с шагом 1/8; каждое данное и ответ по координатам."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
nashli = []
for ab2 in range(1, 301):
    for ac2 in range(1, 301):
        w, h = F(ab2, 2), F(ac2, 2)
        if 2 * w != 3 * h: continue
        for d8 in range(1, 4 * ab2):
            d = F(d8, 8)
            if w - d != 3 * d or 2 * (d + h / 2) != 56: continue
            A, B, C, D, E = (0, 0), (w, 0), (0, h), (d, 0), (d, h / 2)
            assert d / w + F(1, 2) < 1          # E внутри треугольника ABC, как на чертеже
            nashli.append((w, h, d, S(A, B, C), S(D, B, E)))
print([tuple(map(str, t)) for t in nashli])
assert nashli == [(48, 32, 12, 768, 288)]
print('ok: единственное решение, S(ABC) = 768, S(DBE) = 288')
