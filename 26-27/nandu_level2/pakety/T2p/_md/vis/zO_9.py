"""Рисунки T2p-O-9. Координаты в см: A = (0, 0), прямая AE наклонена (15 : 8), B под ней; y вверх."""
import os
from ris import *
u, n = (15 / 17, 8 / 17), (8 / 17, -15 / 17)              # вдоль AC и поперёк, в сторону B
T = lambda s, t: (s * u[0] + t * n[0], s * u[1] + t * n[1])
PT = {'A': T(0, 0), 'B': T(12, 16), 'C': T(24, 0), 'D': T(12, 5), 'E': T(32, 0), 'K': T(12, 0)}
f = Ris(PT, ['AE', 'AB', 'BC', 'BK', 'AD', 'CD', 'BE', 'DE'], U=3.6, mw=400,
        off={'A': (-3.2, 1), 'B': (0, 4.6), 'C': (-1.6, -2.2), 'D': (-1.6, 4.8), 'E': (3.2, -0.6), 'K': (-1.6, -2.2)})
V = {}
V['площадь ACD равна 60 см²'] = f.uslovie(mw=380)
s = f.poly('ACD', BLUE, .4) + f.line('B', 'D', GOLD, .8, True) + f.line('D', 'K', GOLD, 1.4) + f.pryamoy('K', 'C', 'D', INK, 2)
a, b = T(0, -2.6), T(24, -2.6)                            # размерная линия AC, вынесена от чертежа
s += f.line(a, b, BLUE, .5) + f.line(T(0, -2.3), T(0, -2.9), BLUE, .5) + f.line(T(24, -2.3), T(24, -2.9), BLUE, .5)
s += f.txt(T(12, -3.4), '24', -1, 0, BLUE)
V['S(ACD) = AC · DK : 2 = 24 · DK : 2 = 60'] = f.risunok(s, f"площадь {cv(BLUE, 'ACD')}, высота {cv(GOLD, 'DK')}", verh=4)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p-O-9.vis.json'))
