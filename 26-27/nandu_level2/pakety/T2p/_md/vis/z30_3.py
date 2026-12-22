"""Рисунки задачи T2p-30-3. Координаты — в см, y вверх: x = 4, h = 18."""
import os
from ris import *
PT = {'A': (0, 18), 'B': (0, 0), 'C': (32, 0), 'D': (32, 23), 'E': (20, 18), 'F': (20, 0)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DE', 'EA', 'EF', 'BE', 'CE', 'DF'], U=2.5, mw=420, off={'E': (-3, -2)})
V = {}
PINK = '#ff9ed2'                                                        # FCDE: цвет, не занятый другими фигурами
V['б) Чему равна площадь BCE?'] = f.uslovie(mw=420)
xm = f.line('B', (4, 0), GOLD, 1.8) + f.txt((2, 0), 'x', 0, 4.4)      # исходное место x — у B

s = f.line('B', 'F', GOLD, .9) + f.line('A', 'E', GOLD, .9) + f.line('F', 'C', BLUE) + f.line('A', 'B', VIO) + f.line('E', 'F', VIO)
s += xm + f.met('B', 'F', '5x', 'n') + f.met('A', 'E', '5x', 'v') + f.met('F', 'C', '3x', 'n', BLUE)
s += f.met('A', 'B', 'h', 'l', VIO) + f.met('E', 'F', 'h', 'l', VIO, t=.35)
V['BF = AE = 5x, FC = 3x, AB = EF = h.'] = f.risunok(s, f"{cv(GOLD, 'x')} = BF : 5; {cv(VIO, 'h')} = EF")

s = f.poly('DEF', RED, .35) + f.line('E', 'F', VIO, 1.4) + f.met('E', 'F', 'h', 'l', VIO, t=.35)
s += f.line((20, 23), 'E', VIO, .6, True) + f.line((20, 23), 'D', BLUE, 1.1, True) + f.met((20, 23), 'D', '3x', 'v', BLUE)
s += f.pryamoy((20, 23), 'D', 'E', BLUE, 2) + f.line('F', 'C', BLUE) + f.met('F', 'C', '3x', 'n', BLUE) + f.pryamoy('F', 'C', 'E', BLUE, 2)
s += f.line('C', 'D', LAB, .9) + xm
V['высота из D равна FC = 3x и падает на продолжение EF за точку E.'] = f.risunok(
    s, f"а) площадь {cv(RED, 'DEF')}: основание {cv(VIO, 'EF')}, {cv(BLUE, 'высота из D')}.")

s = f.poly('BCE', GREEN, .3) + f.line('E', 'F', VIO, 1.4) + f.met('E', 'F', 'h', 'l', VIO, t=.45)
s += f.pryamoy('F', 'C', 'E', VIO, 2) + xm + f.met('B', 'C', '8x', 'n', GREEN)
V['основание BC = 8x, высота EF = h.'] = f.risunok(s, f"б) площадь {cv(GREEN, 'BCE')}")

d = .55                                                                 # контуры кусков сдвинуты внутрь: вдоль EF две линии
k1 = [(d, d), (20 - d, d), (20 - d, 18 - d), (d, 18 - d)]
k2 = [(20 + d, d), (32 - d, d), (32 - d, 23 - d * 1.31), (20 + d, 18 - d * .85)]
s = f.poly(k1, LAB, .12, 1.0) + f.poly(k2, PINK, .2, 1.0) + f.txt((6, 12), '76', 0, 0, LAB, 3.8) + f.txt((25.6, 15), '66', 0, 0, PINK, 3.8) + xm
V['а на краю ABCDE отрезка EF нет.'] = f.risunok(
    s, f"Вдоль EF идут две линии: одна из периметра {cv(LAB, 'ABFE')}, другая из периметра {cv(PINK, 'FCDE')}.")

s = f.poly(['A', 'B', 'F', 'E'], LAB, .15) + xm + f.met('B', 'F', '5x', 'n', LAB) + f.met('A', 'B', '18', 'l', LAB)
V['BF = 5x и AB = 18.'] = f.risunok(s, f"прямоугольник {cv(LAB, 'ABFE')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p-30-3.vis.json'))
