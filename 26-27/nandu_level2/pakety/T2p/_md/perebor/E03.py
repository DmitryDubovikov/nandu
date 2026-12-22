"""Глава 3: точки в координатах, каждое данное и ответ; GH с шагом 1/4 до 100 см, свободные AE и DH — по сетке."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def d(p, q):                                   # длина отрезка, идущего по горизонтали или вертикали
    assert p[0] == q[0] or p[1] == q[1]
    return abs(p[0] - q[0]) + abs(p[1] - q[1])
otvety, dliny, chert = set(), set(), 0
for q in range(1, 401):
    g = F(q, 4)
    w, h, ef, bk = 6 * g, 5 * g, 3 * g, 2 * g
    if 2 * (w + h) != 132: continue
    for i in range(1, 30):                     # AE = i/30 свободного места AB − EF
        for j in range(1, 30):                 # DH = j/30 свободного места CD − GH
            ae, dh = (w - ef) * F(i, 30), (w - g) * F(j, 30)
            A, B, C, D, K, L = (0, 0), (w, 0), (w, h), (0, h), (w + bk, 0), (w + bk, ef)
            E, f, H, G = (ae, 0), (ae + ef, 0), (dh, h), (dh + g, h)
            gh = d(G, H)
            assert d(A, B) == d(C, D) == 6 * gh and d(B, C) == d(A, D) == 5 * gh and d(E, f) == 3 * gh
            assert d(B, K) == 2 * gh and d(K, L) == d(E, f) and K[0] == L[0] and 0 < E[0] < f[0] < w and 0 < H[0] < G[0] < w
            assert d(A, B) + d(B, C) + d(C, D) + d(D, A) == 132
            otvety.add((S(B, K, L, C), S(E, f, G, H))); dliny.add(gh); chert += 1
print(chert, 'чертежей с разными AE и DH; GH =', *dliny, '; ответы', [tuple(map(str, t)) for t in otvety])
assert dliny == {6} and otvety == {(288, 360)}
print('ok: GH = 6, S(BKLC) = 288, S(EFGH) = 360 при любых AE и DH')
