"""Рисунки T2p-O-10. Координаты в см: A = (0, 0), AC горизонтальна, y вверх."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (10, 18), 'C': (40, 0), 'D': (32, -12), 'E': (10, 0), 'F': (32, 0)}
f = Ris(PT, ['AB', 'BC', 'CD', 'AD', 'AC', 'BE', 'DF', 'BF'], U=2.4, mw=420, off={'A': (-3.2, 1.2), 'C': (3.2, 1.2), 'E': (0, 4.4), 'F': (3, -1.6)})
V = {}
V['б) Чему равна площадь ABFD?'] = f.uslovie(mw=400)
s = f.poly('ABC', BLUE, .35) + f.poly('ACD', GREEN, .35) + f.line('A', 'C', INK, 1.2)
s += f.line('B', 'E', BLUE, 1) + f.line('D', 'F', GREEN, 1) + f.pryamoy('E', 'C', 'B', INK, 2) + f.pryamoy('F', 'A', 'D', INK, 2)
s += f.met('B', 'E', '18', 'p', BLUE, t=.55) + f.met('F', 'D', '12', 'l', GREEN, t=.55)
V['S(ABCD) = S(ABC) + S(ACD) = AC · 18 : 2 + AC · 12 : 2 = 600'] = f.risunok(s, f"площадь ABCD = площадь {cv(BLUE, 'ABC')} + площадь {cv(GREEN, 'ACD')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p-O-10.vis.json'))
