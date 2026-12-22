"""T2ppp-O-6: плитка a × b, внизу 5 × 2 плитки, над ними 2 × 3; площадь кораблика — по координатам."""
from fractions import Fraction as F


def sh(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


KLETKI = [(i, j) for j in (0, 1) for i in range(5)] + [(i, j) for j in (2, 3, 4) for i in (1, 2)]
assert len(KLETKI) == len(set(KLETKI)) == 16


def otv(a, b):
    p = lambda i, j: (i * a, j * b)
    D, E, G, H, T, N, Z = p(1, 0), p(4, 0), p(5, 2), p(3, 2), p(1, 5), p(1, 2), p(0, 2)
    s = sh(D, E, G, H, T, N, Z)
    assert s == sh(D, E, G, Z) + sh(N, H, T)                             # первая формула
    per = sum((a if dj else b) for i, j in KLETKI for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (i + di, j + dj) not in KLETKI)
    return s, per


polov = [F(k, 2) for k in range(1, 81)]
assert otv(15, 10) == (1650, 250), otv(15, 10)
for i in (0, 1):                                                         # без ширины, без высоты
    assert len({otv(15, b)[i] for b in polov}) > 1 and len({otv(a, 10)[i] for a in polov}) > 1
print('ok: S(DEGHTNZ) = 1650, P(фигуры из стёкол) = 250; решение одно, лишних данных нет')
