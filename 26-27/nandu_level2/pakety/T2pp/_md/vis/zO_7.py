"""Рисунки условия T2pp-O-7. Координаты — в кирпичах x: R = (0, 0), RT = 2, TH = 3, BR = 4, RN = NV = 3; y вверх."""
import os
from ris import *
PT = {'B': (0, 4), 'E': (5, 4), 'H': (5, 0), 'R': (0, 0), 'T': (2, 0), 'W': (2, -6), 'V': (0, -6), 'N': (0, -3)}
f = Ris(PT, ['BE', 'EH', 'HR', 'BV', 'VW', 'WT', 'TE', 'NW'], U=8, mw=200, off={'T': (3, 4.4)})
V = {'в) Чему равна площадь всей фигуры BEHTWV?': f.uslovie()}
otr = [('R', 'T', BLUE, '2x', 'v', .75), ('T', 'H', GREEN, '3x', 'n', .5), ('R', 'B', VIO, '4x', 'l', .375),
       ('R', 'N', GREEN, '3x', 'l', .5), ('N', 'V', GREEN, '3x', 'l', .5)]
s = ''
for a, b, col, m, gde, t in otr:
    s += f.line(a, b, col, 1.3) + f.met(a, b, m, gde, col, t=t)
s += ''.join(f.zas((i, 0), col=LAB, w=.6) for i in range(6)) + ''.join(f.zas((0, j), True, LAB, w=.6) for j in range(-6, 5))
s += f.line('R', (1, 0), GOLD, 2) + f.txt((.5, 0), 'x', 0, 4.4)
V['RT = 2x, TH = 3x, BR = 4x, RN = NV = 3x'] = f.risunok(s, f"Кирпич {cv(GOLD, 'x')} = RT : 2; деления стоят через x.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp-O-7.vis.json'))
