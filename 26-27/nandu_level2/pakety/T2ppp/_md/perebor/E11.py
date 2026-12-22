"""Глава 11: картина GJLN 24 × 12, белая полоса шириной w, рама шириной x; EF = GJ + 6, P(PSVZ) = 136."""
from fractions import Fraction as F


def S(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def P(p):           # контуры идут вдоль осей
    d = [(abs(a[0] - b[0]), abs(a[1] - b[1])) for a, b in zip(p, p[1:] + p[:1])]
    assert all(0 in t for t in d)
    return sum(map(sum, d))


def pr(x0, y0, x1, y1):
    return [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]


def fig(gj, jl, w, x):
    """Прямоугольники по координатам: внешний край рамы, внешний край белой полосы, картина."""
    A, B = gj + 2 * w + 2 * x, jl + 2 * w + 2 * x
    return pr(F(0), F(0), A, B), pr(x, x, A - x, B - x), pr(x + w, x + w, A - x - w, B - x - w)


def dlina(p):
    return p[1][0] - p[0][0]


R, M, K = fig(F(24), F(12), F(3), F(5))
# четыре края каждой полосы одной ширины, картина 24 × 12, прямоугольники лежат один в другом
for vn, nt, d in ((R, M, 5), (M, K, 3)):
    assert nt[0][0] - vn[0][0] == vn[1][0] - nt[1][0] == vn[0][1] - nt[0][1] == nt[2][1] - vn[2][1] == d
assert (dlina(K), K[0][1] - K[3][1]) == (24, 12)
assert (dlina(M), M[0][1] - M[3][1]) == (30, 18) and (dlina(R), R[0][1] - R[3][1]) == (40, 28)


def polosa(vn, nt):     # полоса разрезана на четыре прямоугольника без дыр и наложений
    (a, d), (b, _), (_, c), _ = vn
    (p, s), (q, _), (_, r), _ = nt
    return [pr(a, s, b, d), pr(a, c, b, r), pr(a, r, p, s), pr(q, r, b, s)]


assert sum(map(S, polosa(R, M) + polosa(M, K))) + S(K) == S(R) == 1120
assert dlina(M) - dlina(K) == 6 and P(R) == 136

# перебор: шаг 1/2 см; данные — GJ, JL, EF − GJ, P(PSVZ); ответы — w, x, PS
g = [F(i, 2) for i in range(1, 41)]


def dano_otv(gj, jl, w, x):
    R, M, K = fig(gj, jl, w, x)
    return (dlina(K), K[0][1] - K[3][1], dlina(M) - dlina(K), P(R)), (w, x, dlina(R))


D = (24, 12, 6, 136)
assert [(w, x) for w in g for x in g if dano_otv(F(24), F(12), w, x)[0] == D] == [(3, 5)]
storony = [F(i) for i in range(8, 41)]
vse = [dano_otv(a, b, w, x) for a in storony for b in storony for w in g[:20] for x in g[:20]]
assert {o for d, o in vse if d == D} == {(3, 5, 40)}
for i in range(4):      # без любого одного данного ответ не единственный
    assert len({o for d, o in vse if all(d[j] == D[j] for j in range(4) if j != i)}) > 1, i
print('ok: w = 3, x = 5, PS = 40; решение единственно, без любого данного ответ не единственный')
