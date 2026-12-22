"""Глава 6: точки в координатах, каждое данное и ответ, единственность решения (длины с шагом 1/2 до 60 см), лишние данные."""
from itertools import product
from math import hypot, sqrt
def d(p, q): return hypot(p[0] - q[0], p[1] - q[1])
def P(*p): return sum(d(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))
def S(*p): return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2
eq = lambda a, b: abs(a - b) < 1e-9
SH = [i / 2 for i in range(1, 121)]

# пример 1: сторона квадрата x, CE = h, CD = w свободны; DE считается по координатам
def fig1(x, h, w):
    return (0, 0), (x, 0), (x, x), (x + w, x), (x, x + h), (0, x + h), (0, x)
n1 = []
for x, h in product(SH, SH):
    A, B, C, _, E, F, G = fig1(x, h, 1)
    if not (eq(P(A, B, C, G), 80) and eq(P(G, C, E, F), 64)): continue
    for w in SH:
        A, B, C, D, E, F, G = fig1(x, h, w)
        if eq(d(D, E), d(A, B)) and eq(P(C, D, E), 48):
            n1.append((x, h, w, round(P(A, B, C, D, E, F), 6), S(C, D, E)))
print(n1)
assert n1 == [(20, 12, 16, 128, 96)]

# пример 2: AB = x, BD = h свободны; вершины равносторонних треугольников по координатам
def fig2(x, h):
    return (0, 0), (x, 0), (x + h * sqrt(3) / 2, h / 2), (x, h), (x / 2, h + x * sqrt(3) / 2), (0, h)
n2 = []
for x, h in product(SH, SH):
    A, B, C, D, E, F = fig2(x, h)
    assert eq(d(B, C), h) and eq(d(C, D), h) and eq(d(D, E), x) and eq(d(E, F), x)
    if eq(P(A, B, D, E, F), 78) and eq(P(A, B, C, D, F), 72):
        n2.append((x, h, round(P(A, B, C, D, E, F), 6), S(A, B, D, F)))
print(n2)
assert n2 == [(18, 12, 90, 216)]
print('ok: пример 1 — 128 и 96; пример 2 — 90 и 216; решения единственные')

# лишние данные: без любого одного данного ответ не единственный (длины целые, 1–60).
# Пример 1 — без теоремы Пифагора: DE = v считается отдельной длиной (по Пифагору DE = AB можно вывести из трёх периметров).
def otvety(usl, ans, k, n):
    u = [q for i, q in enumerate(usl) if i != k]
    return {ans(*t) for t in product(range(1, 61), repeat=n) if all(q(*t) for q in u)}
u1 = [lambda x, h, w, v: x == 20, lambda x, h, w, v: x + h == 32, lambda x, h, w, v: v == x, lambda x, h, w, v: h + w + v == 48]
a1 = lambda x, h, w, v: (3 * x + w + v + x + h, w * h / 2)
u2 = [lambda x, h: 3 * x + 2 * h == 78, lambda x, h: 2 * x + 3 * h == 72]
a2 = lambda x, h: (3 * x + 3 * h, x * h)
for u, a, n, verno in ((u1, a1, 4, (128, 96)), (u2, a2, 2, (90, 216))):
    assert otvety(u, a, None, n) == {verno}
    for k in range(len(u)):
        z = otvety(u, a, k, n)
        print('без данного', k + 1, '— разных ответов', len(z))
        assert len(z) > 1
print('ok: лишних данных нет')
