"""Рисунки T2p-O-12. Координаты в см: A = (0, 0), AD горизонтальна, y вверх."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (0, 10), 'C': (20, 25), 'D': (20, 0), 'E': (14.4, 29.2)}
f = Ris(PT, ['AB', 'BC', 'CD', 'AD', 'BE', 'CE'], U=2.6, mw=330, off={'B': (-3.2, 0), 'C': (3.2, 0), 'E': (0, -2.2)})
V = {}
V['а) Чему равен периметр BCE?'] = f.uslovie(mw=320)
s = f.poly('ABCD', BLUE, .15) + f.line('B', 'C', GOLD, 1.4) + f.line('C', 'D', GOLD, 1.4)
s += f.met('A', 'B', '10', 'l', BLUE) + f.met('A', 'D', '20', 'n', BLUE) + f.met('C', 'D', 'BC', 'p') + f.txt((10, 17.5), 'BC', 2.6, 5)
V['P(ABCD) = 10 + BC + BC + 20 = 80'] = f.risunok(s, f"периметр {cv(BLUE, 'ABCD')}, в нём два отрезка длины {cv(GOLD, 'BC')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p-O-12.vis.json'))
