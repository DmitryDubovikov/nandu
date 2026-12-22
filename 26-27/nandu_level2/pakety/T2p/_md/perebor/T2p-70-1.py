"""T2p-70-1: шесть длин DL, LC, BK, KC, KF, LH свободны, шаг 1/2 см; каждое данное и ответ — по координатам вершин."""
from fractions import Fraction as F
from itertools import product
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def P(*p):
    return sum(abs(p[i][0] - p[i - 1][0]) + abs(p[i][1] - p[i - 1][1]) for i in range(len(p)))   # только для прямоугольников по осям
nashli = []
sh = [F(i, 2) for i in range(1, 71)]
for DL, LC in product(sh, sh):
    if DL != 2 * LC: continue
    for BK, KC in product(sh, sh):
        if BK != KC: continue
        A, B, C, D = (0, 0), (DL + LC, 0), (DL + LC, BK + KC), (0, BK + KC)
        E, K, L = (DL, BK), (DL + LC, BK), (DL, BK + KC)
        if P(A, B, C, D) != 64 or P(E, K, C, L) != 26: continue
        for KF, LH in product(sh, sh):
            if KF != DL: continue
            f, G, H = (B[0] + KF, BK), (B[0] + KF, C[1] + LH), (DL, C[1] + LH)
            if P(E, f, G, H) != 70: continue
            pp, q = (f[0], 0), (0, G[1])
            v = S(D, B, f, H)
            assert v == S(A, pp, G, q) - S(A, B, D) - S(B, pp, f) - S(f, G, H) - S(H, q, D)
            nashli.append((LC, KC, KC + LH, S(A, B, K, E), S(B, f, G, C), v))
print([tuple(map(str, t)) for t in nashli])
assert nashli == [(6, 7, 17, 84, 186, 339)]
# определитель системы (3x + 2h, x + h, 3x + w) не равен нулю ⇒ единственность и вне сетки
det = 3 * (1 * 1 - 0 * 0) - 2 * (1 * 1 - 0 * 3) + 0
assert det == 1
# лишних данных нет: сдвинем правую часть одного данного, остальные пять сохраним ⇒ каждый раз другой чертёж и другие ответы
def reshit(M):
    M = [[F(v) for v in r] for r in M]; n = len(M)
    for i in range(n):
        p = next(r for r in range(i, n) if M[r][i] != 0); M[i], M[p] = M[p], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for r in range(n):
            if r != i: M[r] = [u - M[r][i] * v for u, v in zip(M[r], M[i])]
    return [r[-1] for r in M]
def otvety(DL, LC, BK, KC, KF, LH):
    assert min(DL, LC, BK, KC, KF, LH) > 0
    w, h, W, H = DL + LC, BK + KC, DL + LC + KF, BK + KC + LH
    return S((0, 0), (w, 0), (w, BK), (DL, BK)), S((w, 0), (W, BK), (W, H), (w, h)), S((0, h), (w, 0), (W, BK), (DL, H))
#      DL LC BK KC KF LH
SYS = [[1, -2, 0, 0, 0, 0, 0], [0, -2, 0, 0, 1, 0, 0], [0, 0, 1, -1, 0, 0, 0],
       [2, 2, 2, 2, 0, 0, 64], [0, 2, 0, 2, 0, 0, 26], [0, 2, 0, 2, 2, 2, 70]]
baza = otvety(*reshit(SYS)); assert baza == (84, 186, 339)
for i in range(6):
    M = [r[:] for r in SYS]; M[i][-1] += F(1, 10)
    assert otvety(*reshit(M)) != baza, i
print('ok: единственное решение, S(ABKE) = 84, S(BFGC) = 186, S(DBFH) = 339')
