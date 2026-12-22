"""Глава 12: точки в координатах, каждое данное и ответ, единственность решения (длины с шагом 1/2 до 60 см)."""
from fractions import Fraction as F
from math import isqrt
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def d(p, q):                                       # длина отрезка; None, если она не рациональна
    s = F((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)
    n, m = isqrt(s.numerator), isqrt(s.denominator)
    return F(n, m) if n * n == s.numerator and m * m == s.denominator else None
def P(*p):
    t = [d(p[i], p[(i + 1) % len(p)]) for i in range(len(p))]
    return None if None in t else sum(t)
SH = [F(i, 2) for i in range(1, 121)]

# пример 1: AB, BC, AE, AG свободны
n1 = []
for bc in SH:
    for ab in SH:
        if ab != 2 * bc: continue
        for ae in SH:
            if ae >= ab: continue
            A, B, C, D, E = (0, 0), (ab, 0), (ab, bc), (0, bc), (ae, 0)
            if S(A, D, E) != 126: continue
            for ag in SH:
                f, G = (ae, -ag), (0, -ag)
                if P(A, E, f, G) == 58 and P(A, B, C, D) == 84:
                    n1.append((bc, ae, ag, P(B, C, D, G, f, E), S(C, D, G, f)))
print([tuple(map(str, t)) for t in n1])
assert n1 == [(14, 18, 11, 106, 575)]

# пример 2: AE, EB, EC свободны
n2 = []
for ae in SH:
    for h in SH:
        A, E, C, D = (0, 0), (ae, 0), (ae, h), (0, h)
        if 2 * (ae + h) != 128: continue
        assert P(A, E, C, D) == 128
        for eb in SH:
            B, f = (ae + eb, 0), (ae + eb, h)
            if d(B, C) == ae and P(E, B, C) == 80 and P(A, B, C, D) == 148:
                n2.append((ae, eb, h, P(E, B, f, C), S(A, B, C, D)))
print([tuple(map(str, t)) for t in n2])
assert n2 == [(34, 16, 30, 92, 1260)]
print('ok: пример 1 — 106 и 575; пример 2 — 92 и 1260; решения единственные')

# лишние данные: без любого одного данного ответ не единственный (длины целые, 1–60)
# пример 2 — без теоремы Пифагора: BC = v считается отдельной длиной (по Пифагору одно из данных можно вывести)
from itertools import product
def otvety(usl, ans, k, n):                        # ответы при всех условиях, кроме k-го
    u = [q for i, q in enumerate(usl) if i != k]
    return {ans(*t) for t in product(range(1, 61), repeat=n) if all(q(*t) for q in u)}
u1 = [lambda b, l, w, h: l == 2 * b, lambda b, l, w, h: w + h == 29, lambda b, l, w, h: b * w == 252, lambda b, l, w, h: l + b == 42]
a1 = lambda b, l, w, h: (2 * (l + b + h), (l + w) * (b + h) / 2)
u2 = [lambda x, w, h, v: x + h == 64, lambda x, w, h, v: v == x, lambda x, w, h, v: w + h + v == 80, lambda x, w, h, v: 2 * x + w + v + h == 148]
a2 = lambda x, w, h, v: (2 * (w + h), (2 * x + w) * h / 2)
for u, a, verno in ((u1, a1, (106, 575)), (u2, a2, (92, 1260))):
    assert otvety(u, a, None, 4) == {verno}
    for k in range(4):
        z = otvety(u, a, k, 4)
        print('без данного', k + 1, '— разных ответов', len(z))
        assert len(z) > 1
print('ok: лишних данных нет')
