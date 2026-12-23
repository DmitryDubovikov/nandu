"""Рисунки условия T2pp-O-6. K = (0, 8), M = (20, 8), R = (21.6, 0), U = (1.6, 0); y вверх.
KP : PM = 1 : 4, UE : ER = 3 : 2; высоты h из U и из P — между прямыми KM и UR."""
import os
from ris import *
PT = {'K': (0, 8), 'M': (20, 8), 'R': (21.6, 0), 'U': (1.6, 0), 'P': (4, 8), 'E': (13.6, 0)}
f = Ris(PT, ['KM', 'MR', 'RU', 'UK', 'PU', 'PE', 'EM'], U=6, mw=460)
V = {}
V['в) Чему равна площадь параллелограмма KMRU?'] = f.uslovie()


def vys(p, y):                                   # перпендикуляр из вершины p на другую параллельную прямую
    x = PT[p][0]
    return f.line(p, (x, y), LAB, .7, True) + f.pryamoy((x, y), p, (x + 1, y), LAB)


s = f.poly('KPU', GREEN, .42) + f.poly('PUE', RED, .42) + vys('U', 8) + vys('P', 0)
s += f.txt((1.6, 5), 'h', 3, 1, LAB) + f.txt((4, 3), 'h', 3, 1, LAB)
s += f.line('K', 'P', GREEN, 1.6) + f.line('U', 'E', RED, 1.6)
V['S(PUE) : S(KPU) = UE : KP = 3 : 1'] = f.risunok(
    s, f"{cv(GREEN, 'KPU')} и {cv(RED, 'PUE')}: основания {cv(GREEN, 'KP')} и {cv(RED, 'UE')}, пунктир h — расстояние между параллельными KM и UR")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp-O-6.vis.json'))
