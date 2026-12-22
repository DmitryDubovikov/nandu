"""Рисунки T2p-O-4. Координаты в см: AB = 24, BC = 16, AE = 10, BF = 6, CG = 8; A = (0, 0), y вверх."""
import os
from ris import *
V = {}
PT = {'A': (0, 0), 'B': (24, 0), 'C': (24, 16), 'D': (0, 16), 'E': (10, 0), 'F': (24, 6), 'G': (16, 16)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'EF', 'FG', 'EG'], U=3.2, mw=370)
V['б) Чему равна площадь AEGD?'] = f.uslovie(mw=370)
s = ''.join(f.poly(t, RED, .28, .6) for t in ('AEGD', 'EBF', 'FCG')) + f.poly('EFG', BLUE, .4)
s += f.met('A', 'E', '10', 'n', RED) + f.met('B', 'F', '6', 'p', RED) + f.met('G', 'C', '8', 'v', RED)
V['S(EFG) = S(ABCD) − S(EBF) − S(FCG) − S(AEGD)'] = f.risunok(
    s, f"{cv(BLUE, 'EFG')} — прямоугольник ABCD без {cv(RED, 'трёх лишних кусков')}.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p-O-4.vis.json'))
