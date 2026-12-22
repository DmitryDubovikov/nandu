"""Глава 2: точки в координатах, каждое данное и ответы, единственность (длины с шагом 1/2 см), нужность каждого данного."""
from math import dist, isclose, sqrt
rav = lambda a, b: isclose(a, b, abs_tol=1e-9)
P = lambda *p: sum(dist(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))
S = lambda *p: abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2


def resheniya(bez=None):
    """Множество пар ответов; bez — какое данное выброшено. Квадрат ABFE ⇒ BF = AB."""
    n, M = set(), 100                                # M — граница перебора в половинках см
    for h2 in range(1, M):
        for w2 in range(h2 + 1, M):
            if bez != 'FC' and w2 - h2 != 10: continue
            for g2 in range(1, M):
                if bez != 'CG' and g2 != h2 + 4: continue
                for d2 in range(1, M):
                    if bez != 'DG' and d2 != h2 + 8: continue
                    if bez != 'P' and h2 + 2 * w2 + g2 + d2 != 162: continue
                    if not abs(g2 - d2) < h2 < g2 + d2: continue        # треугольник CDG существует
                    n.add(((h2 + g2 + d2) / 2, h2 * w2 / 4, h2 / 2, w2 / 2, g2 / 2, d2 / 2))
    return n


n = resheniya()
print(n)
assert n == {(45, 234, 13, 18, 15, 17)}
for b in ('FC', 'CG', 'DG', 'P'):
    k = len({r[:2] for r in resheniya(b)})
    print('без', b, '— пар ответов:', k)
    assert k > 1

y = (15 ** 2 - 17 ** 2 + 13 ** 2) / 26
A, B, C, D, E, F = (0, 13), (0, 0), (18, 0), (18, 13), (13, 13), (13, 0)
G = (18 + sqrt(15 ** 2 - y * y), y)
assert rav(dist(A, B), dist(B, F)) and rav(dist(E, F), dist(A, E)) and rav(dist(A, B), dist(A, E))
assert rav(dist(F, C), 5) and rav(dist(C, G), dist(C, D) + 2) and rav(dist(D, G), dist(C, D) + 4)
assert rav(P(A, B, C, G, D), 81)
assert G[0] > 18 and 0 < G[1] < 13                   # G справа от CD, пятиугольник выпуклый
assert rav(P(C, D, G), 45) and rav(S(A, B, C, D), 234)
print('ok: решение единственное, x = 13, P(CDG) = 45, S(ABCD) = 234')
