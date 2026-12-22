"""Глава 12: стрелка FHKNQTV на сетке 1 см (24), большая — клетка 3 см (216), маленькая — стороны вдвое короче (6)."""
from fractions import Fraction as F


def S(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def storony2(p):    # квадраты длин сторон
    return [(a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 for a, b in zip(p, p[1:] + p[:1])]


T = {'F': (0, 5), 'H': (4, 5), 'K': (4, 8), 'N': (8, 4), 'Q': (4, 0), 'T': (4, 3), 'V': (0, 3)}
pt = lambda s, k=F(1): [(T[c][0] * k, T[c][1] * k) for c in s]
st = 'FHKNQTV'

assert all(z == int(z) for p in T.values() for z in p)                       # вершины в точках сетки
assert T['H'][0] == T['T'][0] == T['K'][0] == T['Q'][0] == 4                  # KQ — линия сетки, H и T на ней
assert (S(pt('FHTV')), S(pt('KNQ'))) == (8, 16) and S(pt('FHTV')) + S(pt('KNQ')) == S(pt(st)) == 24


def v_strelke(x, y):    # точка внутри: луч вправо
    p, r = pt(st), False
    for (a, b), (c, d) in zip(p, p[1:] + p[:1]):
        if (b > y) != (d > y) and x < a + (y - b) * (c - a) / F(d - b):
            r = not r
    return r


# независимый счёт: четыре четверти каждой клетки (по диагоналям) целиком внутри или снаружи
chetv = [(F(1, 2), F(1, 6)), (F(1, 2), F(5, 6)), (F(1, 6), F(1, 2)), (F(5, 6), F(1, 2))]
assert F(sum(v_strelke(i + a, j + b) for i in range(8) for j in range(8) for a, b in chetv), 4) == 24

# большая и маленькая: каждая сторона в 3 раза длиннее / вдвое короче
assert storony2(pt(st, F(3))) == [9 * q for q in storony2(pt(st))]
assert storony2(pt(st, F(1, 2))) == [q / 4 for q in storony2(pt(st))]
assert (S(pt(st)), S(pt(st, F(3))), S(pt(st, F(1, 2)))) == (24, 216, 6) == (24, 24 * 9, F(24, 4))

# лишних данных нет: без стороны клетки, без клетки большой стрелки, без «вдвое» ответ не единственный
g = [F(i, 2) for i in range(1, 13)]
assert len({S(pt(st, k)) for k in g}) == len(g) and [k for k in g if S(pt(st, k)) == 24] == [1]
assert len({S(pt(st, k)) for k in g if k > 1}) > 1 and [k for k in g if S(pt(st, k)) == 216] == [3]
assert len({S(pt(st, 1 / k)) for k in g if k > 1}) > 1 and [k for k in g if S(pt(st, 1 / k)) == 6] == [2]
print('ok: площади 24, 216 и 6; решение единственно, лишних данных нет')
