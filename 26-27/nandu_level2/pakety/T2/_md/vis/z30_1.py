"""Рисунки задачи T2-30-1. Координаты — в кирпичах x = BC : 2, y вверх."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (6, 0), 'C': (6, 2), 'D': (0, 2), 'M': (3, 2), 'K': (3.5, 2 + 3.75 ** .5)}   # DK = 4, MK = 2
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'DK', 'MK'], U=13, mw=420, off={'M': (-3, -1.8)})
V = {}
V['б) Чему равен периметр DMK?'] = f.uslovie()
xm = f.line('B', (6, 1), GOLD, 1.8) + f.txt((6, .5), 'x', 3.6, 1.1)      # исходное место x — на BC
dk = lambda col: f.txt((1.75, 2 + 3.75 ** .5 / 2), '4x', -2.6, -2.4, col)
mk = lambda col: f.txt((3.25, 2 + 3.75 ** .5 / 2), '2x', 4.8, 1.6, col)

s = f.line('A', 'B', BLUE) + f.line('D', 'A', VIO) + f.line('B', 'C', VIO) + f.line('D', 'C', GREEN) + f.zas('M', True, GREEN)
s += xm + f.met('A', 'B', '6x', 'n', BLUE) + f.met('D', 'A', '2x', 'l', VIO)
s += f.met('D', 'M', '3x', 'n', GREEN) + f.met('M', 'C', '3x', 'n', GREEN)
V['BC = DA = 2x, AB = 6x, DM = CM = 3x, сетка с шагом x.'] = f.risunok(
    s, f"{cv(GOLD, 'x')} = BC : 2", fon=f.setka(0, 0, 6, 2))

s = f.poly('ABCD', BLUE, .3) + f.met('A', 'B', '6x', 'n', BLUE) + f.met('B', 'C', '2x', 'p', BLUE)
V['ABCD — прямоугольник со сторонами AB = 6x и BC = 2x.'] = f.risunok(s, f"а) площадь {cv(BLUE, 'ABCD')}")

c = ((PT['K'][0]) / 2, (2 + PT['K'][1]) / 2)                             # середина DK
s = f.line('B', 'C', VIO, 1.4) + f.met('B', 'C', '2x', 'p', VIO) + f.line('M', 'K', VIO, 1.4) + mk(VIO)
s += f.line('D', 'K', VIO, 1.4)
(X, Y), (X1, Y1) = f.xy(c), f.xy('D')
n = ((X - X1) ** 2 + (Y - Y1) ** 2) ** .5
nx, ny = (Y - Y1) / n * 1.6, -(X - X1) / n * 1.6                         # засечка поперёк DK
s += f"<line x1='{r2(X - nx)}' y1='{r2(Y - ny)}' x2='{r2(X + nx)}' y2='{r2(Y + ny)}' stroke='{LAB}' stroke-width='0.9' stroke-linecap='round'/>"
for t in (.25, .75):
    s += f.txt((PT['K'][0] * t, 2 + (PT['K'][1] - 2) * t), '2x', -2.6, -2.4, VIO)
V['наклонные DK и MK тоже измерены кирпичом x.'] = f.risunok(s, f"В DK два отрезка {cv(VIO, 'BC')}, в MK один.")

s = f.poly('DMK', RED, .3) + f.met('D', 'M', '3x', 'n', RED) + mk(RED) + dk(RED)
V['третья сторона DMK — DM = 3x, все три стороны измерены.'] = f.risunok(s, f"б) периметр {cv(RED, 'DMK')}")

s = f.poly('ABCD', BLUE, .22, 0) + f.poly('DMK', RED, .25, 0)
s += ''.join(f.line(a, b, GOLD, 1.3) for a, b in ('AB', 'BC', 'CM', 'MK', 'KD', 'DA')) + f.line('D', 'M', LAB, .9, True)
V['в периметр ABCMKD отрезок DM не входит.'] = f.risunok(
    s, f"{cv(GOLD, 'Край ABCMKD')}; пунктиром — общий отрезок {cv(LAB, 'DM')}.")

s = ''.join(f.line(a, b, GOLD, 1.3) for a, b in ('AB', 'BC', 'CM', 'MK', 'KD', 'DA'))
s += f.met('A', 'B', '6x', 'n') + f.met('B', 'C', '2x', 'p') + f.met('M', 'C', '3x', 'n') + mk(GOLD) + dk(GOLD) + f.met('D', 'A', '2x', 'l')
V['95 = 6x + 2x + 3x + 2x + 4x + 2x'] = f.risunok(s, f"{cv(GOLD, 'P(ABCMKD)')} = 95")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2-30-1.vis.json'))
