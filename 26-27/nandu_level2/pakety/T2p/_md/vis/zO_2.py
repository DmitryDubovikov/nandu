"""Рисунки T2p-O-2. Координаты в см: AB = 25, BC = 12, BE = 14, CF = 9; A = (0, 0), y вверх."""
import os
from ris import *
V = {}

PT = {'A': (0, 0), 'B': (25, 0), 'C': (25, 12), 'D': (0, 12), 'E': (39, 0), 'F': (16, 12)}
f = Ris(PT, ['AE', 'BC', 'CD', 'DA', 'AF', 'BF', 'EF', 'DE'], U=2.6, mw=430, off={'C': (3, -1.4)})
V['б) Чему равна площадь DEF?'] = f.uslovie(mw=430)
s = f.poly('BEF', BLUE, .4) + f.met('B', 'E', '14', 'n', BLUE)
s += f.line('B', 'C', GOLD, 1.3) + f.met('B', 'C', 'BC', 'p', GOLD, t=.72) + f.pryamoy('B', 'E', 'C', GOLD, 2)
s += f.line('F', (16, 0), GOLD, .9, True) + f.pryamoy((16, 0), 'A', 'F', GOLD, 2)
V['S(BEF) = BE · BC : 2 = 84'] = f.risunok(
    s, f"{cv(BLUE, 'BEF')}: основание BE, {cv(GOLD, 'высота из F')} (пунктир) равна {cv(GOLD, 'BC')}.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p-O-2.vis.json'))
