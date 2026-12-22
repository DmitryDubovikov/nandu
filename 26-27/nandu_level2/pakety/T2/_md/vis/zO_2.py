"""Рисунки T2-O-2. Координаты в см, y вверх: AB = 20, BC = 14, над CD треугольник CDE, CE = DE = 14."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (20, 0), 'C': (20, 14), 'D': (0, 14), 'E': (10, 14 + 96 ** .5)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'CE', 'DE'], U=2.8, mw=300, off={'E': (0, -2.2)})
V = {}
V['б) Чему равен периметр CDE?'] = f.uslovie(mw=300)

s = f.line('A', 'B', GREEN, 1.3) + f.met('A', 'B', 'x + 6', 'n', GREEN)
s += ''.join(f.line(p[0], p[1], GOLD, 1.3) for p in ('BC', 'CE', 'ED', 'DA'))
s += f.met('B', 'C', 'x', 'p') + f.met('D', 'A', 'x', 'l')
s += f.txt((15, 14 + 24 ** .5), 'x', 3, -1.8) + f.txt((5, 14 + 24 ** .5), 'x', -3, -1.8)
V['P(ABCED) = AB + BC + CE + ED + DA = (x + 6) + x + x + x + x = 76'] = f.risunok(
    s, f"Периметр ABCED: сторона {cv(GREEN, 'AB = x + 6')} и четыре отрезка длины {cv(GOLD, 'x')}.", mw=320)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2-O-2.vis.json'))
