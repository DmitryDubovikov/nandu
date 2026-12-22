"""Глава 7: точки в координатах, каждое данное и ответ, единственность решения (свободные длины с шагом 1/2)."""
from fractions import Fraction as F
from math import dist, isclose


def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def P(*p):
    return sum(dist(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))


# Пример 1: DE, FC, BC с шагом 1/2 до 40 см; EF = сторона квадрата
n1 = []
for de2 in range(1, 81):
    for fc2 in range(1, 81):
        de, fc = F(de2, 2), F(fc2, 2)
        ef = 2 * de
        if 3 * ef != 4 * fc: continue
        for bc2 in range(1, 81):
            b, w = F(bc2, 2), de + ef + fc
            A, B, C, D = (0, 0), (w, 0), (w, b), (0, b)
            E, f, G, H = (de, b), (de + ef, b), (de + ef, b + ef), (de, b + ef)
            K, L = (de + ef, b + ef + b), (de, b + ef + b)          # GK = BC
            if S(C, f, G) == 96 and isclose(P(C, f, G), 48) and S(A, B, C, D) == 360:
                kraj = (A, B, C, G, K, L, H, E, D)
                assert S(*kraj) == S(A, B, C, D) + S(E, f, G, H) + S(H, G, K, L) + S(C, f, G)   # куски не налезают
                n1.append((de, fc, b, round(P(*kraj), 6), S(*kraj)))
print([tuple(map(str, t)) for t in n1])
assert n1 == [(8, 12, 10, 136, 872)]

# Пример 2: AH, BH, CH с шагом 1/2 до 60 см
n2 = []
for a2 in range(1, 121):
    for b2 in range(1, 121):
        a, b = F(a2, 2), F(b2, 2)
        if 2 * b != 5 * a: continue
        for h2 in range(1, 121):
            h = F(h2, 2)
            A, H, B, C, D, E = (0, 0), (a, 0), (a + b, 0), (a, h), (a + b, -a), (a, -a)      # BD = AH
            if S(B, C, H) == 150 and isclose(P(A, C, H), 40) and isclose(P(B, C, H), 60) and isclose(P(A, B, C), 70):
                kraj = (A, C, B, D, E, H)
                n2.append((a, b, h, round(P(*kraj), 6), S(*kraj)))
print([tuple(map(str, t)) for t in n2])
assert n2 == [(8, 20, 15, 86, 370)]

# Пример 2 без теоремы Пифагора: AC и BC — свободные длины, данные по-прежнему дают один ответ
n3 = set()
for h2 in range(1, 121):
    for x4 in range(1, 121):
        h, x = F(h2, 2), F(x4, 4)
        AC, BC = 40 - h - 2 * x, 60 - h - 5 * x
        if AC > 0 and BC > 0 and AC + BC + 7 * x == 70 and 5 * x * h / 2 == 150:
            n3.add((h, x, AC, BC))
assert n3 == {(15, 4, 17, 25)}
# Лишних данных нет: наклонные — свободные длины; убираем каждое данное по одному — ответов больше одного
def otvety(neizv, dano, otvet, bez):
    """Все длины — целые из neizv; остаются данные, кроме bez; собираем разные пары ответов."""
    from itertools import product
    return {otvet(*v) for v in product(*neizv) if all(d(*v) for i, d in enumerate(dano) if i != bez)}


# 1: de, ef, fc, b = BC, g = GK, s = CG
u1 = [(4, 8, 12), (8, 16, 24), (6, 12, 16, 24), (5, 9, 10, 15, 20), (5, 9, 10, 20), range(16, 40)]
d1 = [lambda de, ef, fc, b, g, s: 2 * de == ef, lambda de, ef, fc, b, g, s: 3 * ef == 4 * fc, lambda de, ef, fc, b, g, s: b == g,
      lambda de, ef, fc, b, g, s: ef * fc == 192, lambda de, ef, fc, b, g, s: ef + fc + s == 48,
      lambda de, ef, fc, b, g, s: (de + ef + fc) * b == 360]
o1 = lambda de, ef, fc, b, g, s: (2 * de + 3 * ef + fc + 2 * b + 2 * g + s, (de + ef + fc) * b + ef * ef + ef * g + ef * fc / 2)
# 2: p = AH, q = BH, h = CH, m = BD, u = AC, v = BC
u2 = [(4, 6, 8, 10), (10, 15, 20, 25), (12, 15, 20, 30), (6, 8, 10), range(5, 35), range(5, 35)]
d2 = [lambda p, q, h, m, u, v: m == p, lambda p, q, h, m, u, v: 2 * q == 5 * p, lambda p, q, h, m, u, v: p + h + u == 40,
      lambda p, q, h, m, u, v: q + h + v == 60, lambda p, q, h, m, u, v: p + q + u + v == 70, lambda p, q, h, m, u, v: q * h == 300]
o2 = lambda p, q, h, m, u, v: (u + v + 2 * m + q + p, (p + q) * h / 2 + q * m)
assert otvety(u1, d1, o1, None) == {(136, 872)} and otvety(u2, d2, o2, None) == {(86, 370)}
for u, d, o in ((u1, d1, o1), (u2, d2, o2)):
    k = [len(otvety(u, d, o, i)) for i in range(len(d))]
    print('ответов без одного данного:', k)
    assert min(k) > 1
print('ok: пример 1 — 136 см и 872 см²; пример 2 — 86 см и 370 см²; решения единственные')
