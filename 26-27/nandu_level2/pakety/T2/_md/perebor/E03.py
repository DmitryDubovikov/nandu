"""Глава 3: точки в координатах, каждое данное и ответ, единственность решения, лишних данных нет."""
from fractions import Fraction as F
from itertools import product
from math import dist, isclose, sqrt


def P(*p):
    return sum(dist(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))


def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2


def otvety(neizv, dano, otvet, bez=None):
    """Разные пары ответов, когда выполнены все данные, кроме данного номер bez."""
    return {otvet(*v) for v in product(*neizv) if all(d(*v) for i, d in enumerate(dano) if i != bez)}


# Пример 1: сторона квадрата x с шагом 1/2 до 60 см
n1 = []
for k in range(1, 121):
    x = k / 2
    A, B, C, D, E, H, G = (-x * sqrt(3) / 2, x / 2), (0, 0), (x, 0), (x, x), (0, x), (3 * x, 0), (3 * x, x)
    assert isclose(dist(A, B), x) and isclose(dist(A, E), x) and isclose(dist(B, E), x) and isclose(dist(C, H), 2 * dist(C, D))
    if isclose(P(A, B, H, G, E), 108):
        assert isclose(S(A, B, H, G, E), S(A, B, E) + S(B, C, D, E) + S(C, H, G, D))      # куски не налезают
        n1.append((x, round(P(C, H, G, D), 6), round(P(A, B, C, D, E), 6)))
assert n1 == [(12, 72, 60)], n1

# Пример 2: w = AB = AD, v = BC = CD, x = BD с шагом 1/2 до 45 см
n2 = []
for w, v, x in product([k / 2 for k in range(1, 91)], repeat=3):
    if 2 * w + x != 54 or 2 * v + x != 76 or 2 * w + 2 * v != 82 or x >= 2 * w or x >= 2 * v: continue
    p, q = sqrt(w * w - x * x / 4), sqrt(v * v - x * x / 4)
    A, B, D, C = (0, 0), (p, -x / 2), (p, x / 2), (p + q, 0)
    E = (p + q / 2 + x / 2 * sqrt(3) / 2, -x / 4 - q * sqrt(3) / 2)
    assert isclose(dist(A, B), dist(A, D)) and isclose(dist(B, C), dist(C, D))
    assert isclose(dist(B, E), dist(B, C)) and isclose(dist(E, C), dist(B, C))
    assert isclose(P(A, B, D), 54) and isclose(P(B, C, D), 76) and isclose(P(A, B, C, D), 82)
    assert isclose(S(A, B, E, C, D), S(A, B, D) + S(B, C, D) + S(B, E, C))
    n2.append((w, v, x, round(dist(A, B), 6), round(P(A, B, E, C, D), 6)))
assert n2 == [(15, 26, 24, 15, 108)], n2

# Каждое данное нужно: без него ответов больше одного (длины — свободные целые числа)
R = range(5, 20)
u1 = [R, R, R, range(10, 41)]         # m = BC, n = CD = HG = BE, t = AB = AE, h = CH = GD
d1 = [lambda m, n, t, h: m == n, lambda m, n, t, h: t == n, lambda m, n, t, h: h == 2 * n,
      lambda m, n, t, h: 2 * t + 2 * m + 2 * h + n == 108]
o1 = lambda m, n, t, h: (2 * h + 2 * n, 2 * t + 2 * m + n)
R1, R2 = range(11, 20), range(22, 31)
u2 = [R1, R1, R2, R2, range(16, 33, 2), (24, 26, 28)]      # AB, AD, BC, CD, BD, BE = EC
d2 = [lambda b, d, m, n, x, e: b == d, lambda b, d, m, n, x, e: m == n, lambda b, d, m, n, x, e: e == m,
      lambda b, d, m, n, x, e: b + d + x == 54, lambda b, d, m, n, x, e: m + n + x == 76, lambda b, d, m, n, x, e: b + d + m + n == 82]
o2 = lambda b, d, m, n, x, e: (b, b + d + n + 2 * e)
for uu, dd, oo, otv in ((u1, d1, o1, (72, 60)), (u2, d2, o2, (15, 108))):
    assert otvety(uu, dd, oo) == {otv}
    k = [len(otvety(uu, dd, oo, i)) for i in range(len(dd))]
    print('ответов без одного данного:', k)
    assert min(k) > 1
print('ok: пример 1 — 72 см и 60 см; пример 2 — 15 см и 108 см; решения единственные')
