"""T2-O-6: все стороны с шагом 1/2 до 30; ответы, чертёж по координатам, нужность каждого периметра, слова «равносторонний» и CD = DE."""
from math import dist, isclose
R = [i / 2 for i in range(1, 61)]
def otvety(bez=''):
    out = set()
    for s in R:                                   # s = BF = CE
        pr = [h for h in R if bez == 'BCEF' or 2 * (s + h) == 50]
        if not pr: continue
        ver = {a + b for a in R for b in R if abs(a - b) < s < a + b           # a = AB, b = AF
               and (bez == 'равносторонний' or a == b == s) and (bez == 'ABF' or a + b + s == 27)}
        niz = {(u, u + v) for u in R for v in R if abs(u - v) < s < u + v           # u = CD, v = DE
               and (bez == 'CD = DE' or u == v) and (bez == 'CDE' or u + v + s == 35)}
        out |= {(u, p + 2 * h + q) for h in pr for p in ver for u, q in niz}
    return out
assert otvety() == {(13, 76)}
for k in ('BCEF', 'ABF', 'CDE', 'равносторонний', 'CD = DE'):
    assert len(otvety(k)) > 1, k
T = {'A': (4.5, 16 + 9 * 3 ** .5 / 2), 'B': (9, 16), 'C': (9, 0), 'D': (4.5, -(13 ** 2 - 4.5 ** 2) ** .5), 'E': (0, 0), 'F': (0, 16)}
P = lambda s: sum(dist(T[s[i]], T[s[(i + 1) % len(s)]]) for i in range(len(s)))
for s, v in (('BCEF', 50), ('ABF', 27), ('CDE', 35), ('ABCDEF', 76), ('AB', 18), ('BF', 18), ('CD', 26), ('DE', 26), ('BC', 32)):
    assert isclose(P(s), v), s                    # для отрезка P — туда и обратно
print('ok: CD = 13, P(ABCDEF) = 76, ответ единственный, каждое данное нужно')
