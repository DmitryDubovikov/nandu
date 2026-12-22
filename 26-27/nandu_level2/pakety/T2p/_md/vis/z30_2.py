"""Рисунки задачи T2p-30-2. Координаты — в кирпичах x = DG: AB = 8, BC = 9, CD = 4; B = (0, 0), BC вертикально, y вверх."""
import os
from ris import *
PT = {'A': (8, 0), 'B': (0, 0), 'C': (0, 9), 'D': (4, 9), 'E': (2, 0), 'F': (0, 4), 'G': (3, 9)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'EF', 'FG', 'EG'], U=8, pole=14, mw=420)
V = {}
V['б) Чему равна площадь EFG?'] = f.uslovie()

def bok(a, b, s, col):
    """Размерная линия вертикального отрезка, вынесенная влево."""
    (X, y1), (_, y2) = f.xy(a), f.xy(b)
    L = lambda x1, y1, x2, y2: f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{col}' stroke-width='0.5'/>"
    return L(X - 8, y1, X - 8, y2) + L(X - 9, y1, X - 7, y1) + L(X - 9, y2, X - 7, y2) + \
        f"<text x='{X - 11}' y='{r2((y1 + y2) / 2 + 1.1)}' fill='{col}' font-size='3.2' text-anchor='middle' font-weight='600'>{s}</text>"

xm = f.line('G', 'D', GOLD, 1.6) + f.met('G', 'D', 'x', 'v')      # исходное место x — DG
SET = f.setka(0, 0, 8, 9)
ug = f.pryamoy('B', 'A', 'C') + f.pryamoy('C', 'D', 'B')
s = xm + f.met('E', 'B', '2x', 'n') + f.met('C', 'G', '3x', 'v') + f.met('B', 'F', '4x', 'l') + f.met('F', 'C', '5x', 'l') + bok('B', 'C', '9x', GOLD)
V['x = DG, EB = 2x, CG = 3x, BF = 4x, FC = 5x, BC = 9x.'] = f.risunok(s, f"{cv(GOLD, 'x')} = DG; все точки стоят в узлах сетки.", fon=SET)

s = f.poly('EBF', GREEN, .4) + f.poly('FCG', VIO, .4) + f.poly('EFG', RED, .5, 1.3) + ug + xm
V['S(EFG) = S(EBCG) − S(EBF) − S(FCG)'] = f.risunok(s, f"{cv(RED, 'EFG')} = EBCG − {cv(GREEN, 'EBF')} − {cv(VIO, 'FCG')}")

s = f.poly('EBCG', BLUE, .3, .5) + f.line('E', 'B', BLUE, 1.6) + f.line('C', 'G', BLUE, 1.6) + f.line('B', 'C', INK, 1.1, True) + ug + xm
V['S(EBCG) = (EB + CG) : 2 · BC'] = f.risunok(s, f"основания {cv(BLUE, 'EB и CG')}, высота BC — пунктир")

s = f.line('A', 'B', BLUE, 1.6) + f.razmer('B', 'A', '8x', 8, BLUE) + xm
V['в отрезке AB восемь кирпичей, AB = 8x.'] = f.risunok(s, f"а) длина {cv(BLUE, 'AB')}", fon=SET)
s = f.poly('EBF', GREEN, .3) + f.poly('FCG', VIO, .3) + f.poly('EFG', RED, .5) + f.met('E', 'B', '2x', 'n', GREEN)
s += f.met('B', 'F', '4x', 'l', GREEN) + f.met('F', 'C', '5x', 'l', VIO) + f.met('C', 'G', '3x', 'v', VIO) + xm
V['с катетами 2x и 4x и без треугольника FCG с катетами 5x и 3x.'] = f.risunok(s, f"б) площадь {cv(RED, 'EFG')}", fon=SET)
s = f.poly('ABCD', INK, .15) + f.razmer('B', 'A', '8x', 8, INK) + f.razmer('C', 'D', '4x', -7.5, INK) + bok('B', 'C', '9x', INK) + xm
V['с основаниями AB = 8x и CD = 4x и высотой BC = 9x.'] = f.risunok(s, 'трапеция ABCD', fon=SET)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p-30-2.vis.json'))
