"""T2p-O-8: три перпендикуляра AB, CD, EF к прямой AE. Координаты в см, y вверх."""
from ris import *
PT = {'A': (0, 0), 'B': (0, 6), 'C': (12, 0), 'D': (12, 19), 'E': (22, 0), 'F': (22, 14)}
f = Ris(PT, ['AE', 'AB', 'CD', 'EF', 'BD', 'DF', 'BF'], U=3.2, mw=400, off={'B': (-3.2, 0), 'F': (3.2, 0), 'C': (0, 4.4), 'D': (0, -2.2)})
V = {'б) Чему равна площадь BDF?': f.uslovie(mw=380)}
s = f.poly('ABDC', BLUE, .3, .6) + f.line('A', 'B', GOLD, 1.3) + f.line('C', 'D', RED, 1.3)
s += f.met('A', 'B', '6', 'l') + f.met('A', 'C', '12', 'n', BLUE) + f.met('C', 'D', '?', 'p', RED, 4, t=.3)
s += f.pryamoy('A', 'B', 'C') + f.pryamoy('C', 'A', 'D') + f.txt((7, 4.2), '150', col=BLUE)
V['(6 + CD) : 2 · 12 = 150'] = f.risunok(s, f"Основания {cv(GOLD, 'AB')} и {cv(RED, 'CD')}, высота {cv(BLUE, 'AC')}.")
zapisat(V, __file__.replace('vis/zO_8.py', 'T2p-O-8.vis.json'))
