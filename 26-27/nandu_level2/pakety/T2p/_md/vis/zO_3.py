"""Рисунки T2p-O-3. Координаты в см: BC = 42, AH = 24, BH = 10; D на AC, CD = 15; E на BC, CE = 20."""
import os
from ris import *
V = {}

PT = {'A': (10, 24), 'B': (0, 0), 'C': (42, 0), 'D': (30, 9), 'E': (22, 0), 'H': (10, 0)}
f = Ris(PT, ['AB', 'BC', 'CA', 'AH', 'BD', 'DE'], U=2.5, mw=420, off={'D': (2.6, -1.8)})
V['б) Чему равна площадь BDE?'] = f.uslovie(mw=420)
K = (42 - 42 * 16 / 25, 42 * 12 / 25)                  # основание перпендикуляра из B на AC
s = f.poly('ABC', BLUE, .15) + f.poly('BCD', GREEN, .4) + f.line('B', K, GOLD, .9, True) + f.pryamoy(K, 'B', 'C', GOLD, 2)
s += f.txt((36, 4.5), '15', 4.4, -1, GREEN) + f.txt((20, 16.5), '25', 4.4, -1, BLUE)
V['S(BCD) : S(ABC) = CD : AC = 15 : 40'] = f.risunok(
    s, f"{cv(GOLD, 'Высота из B')} (пунктир) одна у {cv(GREEN, 'BCD')} и у {cv(BLUE, 'ABC')}.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p-O-3.vis.json'))
