"""Рисунки условия T2pp-O-4. JZ сверху, G снизу; JM : MZ = 4 : 5, GS : SZ = 5 : 3; y вверх."""
import os
from ris import *
PT = {'G': (5, 0), 'J': (0, 14), 'Z': (18, 14), 'M': (8, 14), 'S': (13.125, 8.75)}
f = Ris(PT, ['GJ', 'JZ', 'GZ', 'GM', 'MS'], U=6, mw=460, off={'S': (3.2, 2.6)})
V = {'в) Чему равна площадь треугольника GJZ?': f.uslovie()}
H = (5, 14)                                                              # основание перпендикуляра из G на JZ
s = f.poly('GJM', BLUE, .42) + f.poly('GMZ', GREEN, .42) + f.line('M', 'S', MUT, .6)
s += f.line('G', H, LAB, .7, True) + f.pryamoy(H, 'G', 'J', LAB, 2.8) + f.txt((5, 9), 'h', -2.4, 1, LAB)
s += f.line('J', 'M', BLUE, 1.6) + f.line('M', 'Z', GREEN, 1.6)
s += f.met('J', 'M', '4 части', 'v', BLUE) + f.met('M', 'Z', '5 частей', 'v', GREEN)
V['JM : MZ = S(GJM) : S(GMZ) = 4 : 5'] = f.risunok(
    s, f"{cv(BLUE, 'GJM')} и {cv(GREEN, 'GMZ')}: вершина G общая, высота h одна; основания {cv(BLUE, 'JM')} и {cv(GREEN, 'MZ')}.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp-O-4.vis.json'))
