"""Рисунки условия T2pp-O-1. D = (0, 0), S = (18, 0), DG : GN : NS = 6 : 1 : 2; y вверх."""
import os
from ris import *
PT = {'D': (0, 0), 'W': (7, 12), 'S': (18, 0), 'G': (12, 0), 'N': (14, 0)}
f = Ris(PT, ['DW', 'WS', 'DS', 'WG', 'WN'], U=6, mw=460)
V = {'в) Чему равна площадь DWS?': f.uslovie()}
H = (7, 0)                                                               # основание перпендикуляра из W на DS
s = f.poly('DWG', BLUE, .42) + f.poly('GWN', RED, .42)
s += f.line('W', H, LAB, .7, True) + f.pryamoy(H, 'W', 'D', LAB) + f.txt((7, 4.5), 'h', 2.6, 1, LAB)
s += f.line('D', 'G', BLUE, 1.6) + f.line('G', 'N', RED, 1.6)
s += f.txt((12, 2), '16', 0, 1, LAB, 3)
s += f.met('D', 'G', 'DG', 'n', BLUE) + f.met('G', 'N', 'GN', 'n', RED)
V['S(DWG) : S(GWN) = DG : GN'] = f.risunok(
    s, f"{cv(BLUE, 'DWG')} и {cv(RED, 'GWN')}: вершина W общая, высота h одна; основания {cv(BLUE, 'DG')} и {cv(RED, 'GN')}.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp-O-1.vis.json'))
