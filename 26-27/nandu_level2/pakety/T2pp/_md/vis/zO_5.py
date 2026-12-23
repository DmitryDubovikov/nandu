"""Рисунки условия T2pp-O-5. Координаты в см: HNRS — квадрат 24 × 24, HVZN — 24 × 8, RL = 32; y вверх."""
import os
from ris import *
PT = {'V': (0, 32), 'Z': (24, 32), 'H': (0, 24), 'N': (24, 24), 'S': (0, 0), 'R': (24, 0), 'L': (56, 0)}
f = Ris(PT, ['VZ', 'ZN', 'NR', 'HN', 'VS', 'SL', 'NL'], U=1.8, mw=420, pole=10, off={'N': (3.2, -.6)})
V = {'б) Чему равна площадь VZNLS?': f.uslovie()}
s = f.poly('HVZN', GREEN, .4) + f.poly('NRL', BLUE, .4) + f.pryamoy('R', 'N', 'L', LAB) + f.pryamoy('Z', 'V', 'N', LAB)
s += f.met('H', 'N', 'HN', 'n', GREEN) + f.met('Z', 'N', 'NZ', 'p', GREEN)
s += f.met('N', 'R', 'NR', 'l', BLUE) + f.met('R', 'L', 'RL', 'n', BLUE)
V['NR · RL : 2 = 2 · (HN · NZ)'] = f.risunok(
    s, f"Площадь {cv(BLUE, 'NRL')} равна двум площадям {cv(GREEN, 'HVZN')}.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp-O-5.vis.json'))
