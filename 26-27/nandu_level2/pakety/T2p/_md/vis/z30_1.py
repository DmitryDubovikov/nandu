"""Рисунки задачи T2p-30-1. Координаты — в кирпичах x, A = (0, 0), y вверх; x = 4 см."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (3, 5), 'C': (6, 4), 'D': (8, 0), 'G': (6, -3), 'E': (3, 0), 'F': (6, 0)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DG', 'GA', 'AD', 'BE', 'CG'], U=9, mw=400,
        off={'A': (-3.2, 1.2), 'B': (0, -2.2), 'C': (2.8, -1), 'D': (3.2, 1.2), 'G': (0, 4.6), 'E': (-2.6, 4), 'F': (-2.4, 4)})
V = {}
V['б) Чему равна площадь ABCG?'] = f.uslovie(mw=360)
G = f.setka(0, -3, 8, 5)
xm = f.line('F', (7, 0), GOLD, 1.6) + f.txt((6.5, 0), 'x', 0, 4)      # x — половина FD, у точки F
ug = f.pryamoy('E', 'B', 'A') + f.pryamoy('F', 'C', 'D')
s = xm + f.met('A', 'E', '3x', 'n') + f.met('E', 'F', '3x', 'n') + f.met('F', 'D', '2x', 'v') + f.zas('E') + f.zas('F')
s += f.met('B', 'E', '5x', 'l') + f.met('C', 'F', '4x', 'l') + f.met('F', 'G', '3x', 'l') + ug
V['FD = 2x, AE = EF = FG = 3x, CF = 4x, BE = 5x, сетка с шагом x.'] = f.risunok(s, f"{cv(GOLD, 'x')} = FD : 2", fon=G)
ab = f.poly('ABE', BLUE, .4) + f.poly('BCFE', RED, .3)
dl = f.met('A', 'E', '3x', 'n', BLUE) + f.met('B', 'E', '5x', 'l', INK) + f.met('C', 'F', '4x', 'l', INK)
s = ab + f.poly('CDF', GREEN, .4) + f.line('B', 'E', INK, 1.3) + f.line('C', 'F', INK, 1.3) + ug + dl
s += f.met('E', 'F', '3x', 'n', RED) + f.met('F', 'D', '2x', 'v', GREEN) + xm
V['BCFE — трапеция с основаниями BE и CF и высотой EF.'] = f.risunok(
    s, f"а) площадь ABCD: {cv(BLUE, 'ABE')}, {cv(RED, 'BCFE')} и {cv(GREEN, 'CDF')}", fon=G)
s = ab + f.poly('AFG', VIO, .4) + f.line('B', 'E', INK, 1.3) + f.line('A', 'F', INK, 1.3) + ug
s += f.met('A', 'E', '3x', 'n', VIO) + f.met('E', 'F', '3x', 'n', VIO) + f.met('F', 'G', '3x', 'l', VIO, t=.45) + f.met('B', 'E', '5x', 'l', INK) + f.met('C', 'F', '4x', 'l', INK) + xm
V['угол F в AFG прямой, катеты AF = 6x и FG = 3x.'] = f.risunok(
    s, f"б) площадь ABCG: {cv(BLUE, 'ABE')}, {cv(RED, 'BCFE')} и {cv(VIO, 'AFG')}", fon=G)
CYAN = '#3fd0d8'      # DFG — свой цвет, золотая только черта x
s = f.poly('DFG', CYAN, .3) + f.pryamoy('F', 'D', 'G') + f.met('F', 'D', '2x', 'v', CYAN) + f.met('F', 'G', '3x', 'l', CYAN) + xm
V['угол F в DFG прямой, катеты FD = 2x и FG = 3x.'] = f.risunok(s, f"площадь {cv(CYAN, 'DFG')}", fon=G)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p-30-1.vis.json'))
