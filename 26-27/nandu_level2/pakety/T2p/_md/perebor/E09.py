"""Глава 9, примеры 1 и 2: точки в координатах, каждое данное и ответ, единственность решения (длины с шагом 1/4 см)."""
from fractions import Fraction as F
from math import isclose, dist
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def P(*p):
    return sum(dist(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))
def kv(*p):       # квадраты сторон треугольника по возрастанию: равны у двух треугольников ⇔ треугольники равны
    return sorted((p[i][0] - p[i - 1][0]) ** 2 + (p[i][1] - p[i - 1][1]) ** 2 for i in range(3))
rav = lambda a, b: isclose(a, b, abs_tol=1e-9)

# Пример 1: AB, BC, BE, CF свободны
n1 = []
for a4 in range(1, 38 * 4):
    for b4 in range(1, 38 * 4):
        w, h = F(b4, 4), F(a4, 4)
        if 2 * (w + h) != 76: continue
        for e4 in range(1, b4):
            for f4 in range(1, a4):
                A, B, C, D, E, f = (0, h), (0, 0), (w, 0), (w, h), (F(e4, 4), 0), (w, F(f4, 4))
                if D[1] - f[1] != 7 or kv(A, B, E) != kv(E, C, f) or not rav(P(A, B, E), 40): continue
                n1.append((h, w, E[0], f[1], round(P(A, E, f, D), 9), S(A, E, f, D)))
print([tuple(map(str, t)) for t in n1])
assert n1 == [(15, 23, 8, 8, 64, 225)]

# Пример 2: стороны квадратов свободны, G на CD
n2 = []
for x4 in range(1, 60 * 4):
    for w4 in range(1, x4):
        x, w = F(x4, 4), F(w4, 4)
        A, B, C, D, E, f, G = (0, x), (0, 0), (x, 0), (x, x), (x + w, 0), (x + w, w), (x, w)
        if E[0] - B[0] != 34 or not rav(P(B, C, G), 60) or not rav(P(A, B, E, D), 108): continue
        n2.append((x, w, dist(B, G), dist(D, E), round(P(A, B, G, D), 9), S(B, E, f, G)))
print([tuple(map(str, t)) for t in n2])
assert n2 == [(24, 10, 26, 26, 88, 220)]
print('ok: решение единственное; пример 1: P(AEFD) = 64, S(AEFD) = 225; пример 2: P(ABGD) = 88, S(BEFG) = 220')
