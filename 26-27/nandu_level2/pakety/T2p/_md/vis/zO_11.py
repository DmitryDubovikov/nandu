"""Рисунки T2p-O-11. Координаты в см: A = (0, 0), B = (20, 0) — прямой угол, y вверх."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (20, 0), 'C': (20, 21), 'D': (6, 0), 'E': (20, 10)}
f = Ris(PT, ['AB', 'BC', 'AC', 'DE', 'AE'], U=3, mw=350)
V = {}
V['б) Чему равна площадь ADE?'] = f.uslovie(mw=330)
s = f.poly('ABC', BLUE, .2) + f.poly('DBE', GREEN, .45) + f.pryamoy('B', 'A', 'C', INK, 2)
s += f.met('D', 'B', '14', 'n', GREEN) + f.met('B', 'E', 'BE', 'p', GREEN) + f.met('E', 'C', '11', 'p', BLUE) + f.razmer('A', 'B', '20', 9, BLUE)
V['20 · (BE + 11) : 2 = 3 · (14 · BE : 2)'] = f.risunok(s, f"площадь {cv(BLUE, 'ABC')} = 3 · площадь {cv(GREEN, 'DBE')}", niz=6)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p-O-11.vis.json'))
