"""Рисунки T2-O-5. Координаты в см: A = (0, 0), AB горизонтальна, y вверх."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (20, 0), 'C': (20, 15), 'D': (0, 15), 'E': (0, 30)}
f = Ris(PT, ['AB', 'BC', 'CD', 'AE', 'AC', 'CE'], U=2.4, mw=300, off={'C': (3.2, 1.2)})
V = {}
V['б) Чему равен периметр ABCE?'] = f.uslovie(mw=280)
s = f.poly('ABC', BLUE, .15) + f.line('A', 'C', GOLD, 1.4) + f.line('C', 'E', GOLD, 1.4)
s += f.met('A', 'B', '20', 'n', BLUE) + f.met('B', 'C', '15', 'p', BLUE)
s += f.txt((10, 7.5), 'AC', -3.4, -1.6) + f.txt((10, 22.5), 'CE = AC', 8.4, -1.6)
V['P(ABC) = 20 + 15 + AC = 60'] = f.risunok(s, f"периметр {cv(BLUE, 'ABC')} известен, в нём наклонная {cv(GOLD, 'AC')}, и CE = AC")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2-O-5.vis.json'))
