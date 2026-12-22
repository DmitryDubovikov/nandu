"""T2p-30-1: точки в координатах, каждое данное и ответ, единственность (свободные длины — по сетке)."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
nashli = []
L = [F(i, 2) for i in range(1, 121)]                        # длины с шагом 1/2 до 60 см
for fd in L:
    for af in L:
        if af != 3 * fd: continue
        for cf in L:
            if cf != 2 * fd: continue
            for be in L:
                if 4 * be != 5 * cf: continue
                for fg in L:
                    e = af / 2                              # E — середина AF
                    if fg != e: continue
                    A, E, f, D = (0, 0), (e, 0), (af, 0), (af + fd, 0)
                    B, C, G = (e, be), (af, cf), (af, -fg)
                    if S(D, f, G) != 48: continue
                    P = [A, B, C, D, G]                     # пятиугольник выпуклый
                    z = [(P[i-1][0] - P[i-2][0]) * (P[i][1] - P[i-1][1]) - (P[i-1][1] - P[i-2][1]) * (P[i][0] - P[i-1][0]) for i in range(5)]
                    assert all(v < 0 for v in z)
                    assert S(A, B, E) == 120 and S(B, C, f, E) == 216 and S(C, D, f) == 64 and S(A, f, G) == 144
                    nashli.append((fd, S(A, B, C, D), S(A, B, C, G)))
print([tuple(map(str, t)) for t in nashli])
assert nashli == [(8, 400, 480)]
print('ok: единственное решение, S(ABCD) = 400, S(ABCG) = 480')

# лишнего данного нет: без любого одного данного ответ не единственный
from itertools import product
def otvety(bez):
    out = set()
    M = [F(i) for i in range(1, 25)]
    nakl = [(F(0), F(1))] + ([(F(3, 5), F(4, 5)), (F(-3, 5), F(4, 5))])      # направление отрезка: (cos, sin) к AD
    for fd in M:
        for af in ([3 * fd] if bez != 'AF = 3FD' else M):
            for cf in ([2 * fd] if bez != 'CF = 2FD' else M):
                for be in ([F(5, 4) * cf] if bez != '4BE = 5CF' else M):
                    for e in ([af / 2] if bez != 'E — середина AF' else [m for m in M if m < af]):
                        for fg in ([e] if bez != 'FG = AE' else M):
                            for (cb, sb), (cg, sg) in product(nakl if bez == 'BE ⊥ AD' else nakl[:1], nakl if bez == 'AD ⊥ CG' else nakl[:1]):
                                A, D, f = (0, 0), (af + fd, 0), (af, 0)
                                B, C, G = (e + be * cb, be * sb), (af + cf * cg, cf * sg), (af - fg * cg, -fg * sg)
                                k = 48 / S(D, f, G) if bez != 'S(DFG) = 48' else 1      # подобно растягиваем до S(DFG) = 48
                                P = [A, B, C, D, G]
                                z = [(P[i-1][0] - P[i-2][0]) * (P[i][1] - P[i-1][1]) - (P[i-1][1] - P[i-2][1]) * (P[i][0] - P[i-1][0]) for i in range(5)]
                                if all(v < 0 for v in z): out.add((k * S(A, B, C, D), k * S(A, B, C, G)))
    return out
assert otvety('') == {(400, 480)}
for d in ('AF = 3FD', 'CF = 2FD', '4BE = 5CF', 'E — середина AF', 'FG = AE', 'BE ⊥ AD', 'AD ⊥ CG', 'S(DFG) = 48'):
    n = len({o[0] for o in otvety(d)}), len({o[1] for o in otvety(d)})
    print('без', d, '— разных ответов а), б):', n)
    assert len(otvety(d)) > 1, d
print('ok: лишних данных нет')
