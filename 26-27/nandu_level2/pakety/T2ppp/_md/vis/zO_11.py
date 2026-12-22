"""Рисунки условия T2ppp-O-11. Координаты — в метрах, y вверх: бассейн BNSZ 20 × 16, дорожка 4, внешний край DGMV 28 × 24."""
import os
from ris import *
V = {}
PT = {'D': (0, 0), 'G': (28, 0), 'M': (28, 24), 'V': (0, 24), 'B': (4, 4), 'N': (24, 4), 'S': (24, 20), 'Z': (4, 20)}
SEG = ['DG', 'GM', 'MV', 'VD', 'BN', 'NS', 'SZ', 'ZB']
f = Ris(PT, SEG, U=4, mw=440, off={'B': (2.8, -1.6), 'N': (-2.8, -1.6), 'S': (-2.8, 4.2), 'Z': (2.8, 4.2)})
V['б) Чему равна площадь бассейна BNSZ?'] = f.uslovie()
s = f.line('D', 'G', INK, 1.1)
s += f.line((0, 4), 'B', GOLD, 1.3) + f.line('B', 'N', BLUE, 1.3) + f.line('N', (28, 4), GOLD, 1.3)
s += f.met((0, 4), 'B', '4', 'v') + f.met('N', (28, 4), '4', 'v') + f.met('B', 'N', '20', 'v', BLUE) + f.met('D', 'G', 'DG', 'n', INK)
V['DG = 4 + BN + 4 = 4 + 20 + 4'] = f.risunok(
    s, f"DG = {cv(GOLD, 'ширина дорожки')} + {cv(BLUE, 'BN')} + {cv(GOLD, 'ширина дорожки')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp-O-11.vis.json'))
