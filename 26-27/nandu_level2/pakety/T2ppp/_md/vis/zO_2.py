"""Рисунки условия T2ppp-O-2. Координаты — в сторонах малого квадрата, y вверх: большие квадраты 2 × 2 стоят 5 × 2,
у середины каждой их внешней стороны — малый квадрат 1 × 1."""
import os
from ris import *
V = {}
kv = lambda x, y, a: [(x, y), (x + a, y), (x + a, y + a), (x, y + a)]
BZ = [kv(2 * i, 2 * j, 2) for i in (0, 2, 4) for j in (0, 1)]                      # закрашенные большие
B0 = [kv(2 * i, 2 * j, 2) for i in (1, 3) for j in (0, 1)]
MZ = [kv(2 * i + .5, y, 1) for i in (1, 3) for y in (-1, 4)] + [kv(x, 2 * j + .5, 1) for x in (-1, 10) for j in (0, 1)]
M0 = [kv(2 * i + .5, y, 1) for i in (0, 2, 4) for y in (-1, 4)]
SEG = [(d[i], d[(i + 1) % 4]) for d in BZ + B0 + MZ + M0 for i in range(4)]
f = Ris({'1': (-1, -1), '2': (11, 5)}, SEG, U=8, mw=460, pole=6)
f.PT.clear()                               # точки нужны были только для границ чертежа
fill = lambda D, col, op, w=.5: ''.join(f.poly(d, col, op, w) for d in D)
V['б) Чему равен периметр всей фигуры?'] = f.uslovie(fill(BZ + MZ, MUT, .55, 0))
s = fill(BZ, BLUE, .4) + fill(MZ, GREEN, .5)
s += f.line((5, -1.4), (5, 5.4), INK, .6, True) + f.line((-1.4, 2), (11.4, 2), INK, .6, True)
V['6 · S(большого квадрата) + 8 · S(малого квадрата) = 1568'] = f.risunok(
    s, f"Закрашены {cv(BLUE, '6 больших квадратов')} и {cv(GREEN, '8 малых')}.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp-O-2.vis.json'))
