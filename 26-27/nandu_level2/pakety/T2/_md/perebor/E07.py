"""Глава 7: точки в координатах, каждое данное и оба ответа, единственность ответов, лишних данных нет."""
from fractions import Fraction as F
from itertools import product
from math import dist, isclose


def P(*p):
    return sum(dist(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))


def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2


A, B, C, D, E, f = (5, 20), (0, 8), (24, 8), (15, 20), (0, 0), (24, 0)
assert B[0] == E[0] and C[0] == f[0] and B[1] == C[1] and E[1] == f[1]          # BEFC — прямоугольник
assert dist(B, C) == 3 * dist(B, E)
assert isclose(P(A, B, C, D), 62) and isclose(P(A, B, E, f, C, D), 78)
assert P(B, E, f, C) == 64 and S(B, E, f, C) == 192
assert S(A, B, E, f, C, D) == S(A, B, C, D) + S(B, E, f, C)                      # куски не налезают
assert dist(B, C) < dist(A, B) + dist(D, A) + dist(C, D)                         # четырёхугольник существует

# BE, BC и сумма r = AB + CD + DA свободны, шаг 1/2 см; m = EF (в прямоугольнике равна BC), n = FC (равна BE)
L = [F(i, 2) for i in range(1, 157)]


def otvety(bez=None):
    out = set()
    for be, bc in product(L, L):
        if bez != 'BC = 3BE' and bc != 3 * be: continue
        if bez == 'P(ABCD)': rr = [78 - 2 * be - bc]
        elif bez == 'P(ABEFCD)': rr = [62 - bc]
        else:
            rr = [62 - bc] if 62 + 2 * be == 78 else []
        out |= {(2 * (be + bc), be * bc) for r in rr if r > bc}                  # r > BC: четырёхугольник ABCD замыкается
    return out


assert otvety() == {(64, 192)}
# без «BEFC — прямоугольник»: EF и FC свободны (четырёхугольник), BC = 3BE и оба периметра выполнены
bp = {be + 3 * be + m + n for be, m, n in product(L[:40], L[:80], L[:40]) if be + m + n - 3 * be == 16 and 62 - 3 * be > 3 * be
      and 2 * max(be, 3 * be, m, n) < 4 * be + m + n}
k = {d: len(otvety(d)) for d in ('BC = 3BE', 'P(ABCD)', 'P(ABEFCD)')} | {'прямоугольник': len(bp)}
print('ответов без одного данного:', k)
assert min(k.values()) > 1
print('ok: P(BEFC) = 64 см, S(BEFC) = 192 см²; ответы единственные, лишних данных нет')
