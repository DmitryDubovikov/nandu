"""Рисунки T2-70-1. Координаты — в см: x = BG = 10, w = BE = 14; A = (0, 0), y вверх."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (16, 0), 'C': (16, 16), 'D': (0, 16), 'E': (30, 0), 'F': (30, 10), 'G': (16, 10), 'K': (42, 5)}
OFF = {'B': (0, 4.6), 'C': (1.6, -2), 'E': (0, 4.6), 'F': (3, -1), 'G': (-2.8, 1.2), 'K': (3, 1.2)}
f = Ris(PT, ['AE', 'BC', 'CD', 'DA', 'EF', 'FG', 'EK', 'KF'], U=3.6, off=OFF, mw=525, pole=14)
V = {}
V['в) Чему равна площадь AEFGCD?'] = f.uslovie(mw=470)
xm = f.line('B', 'G', GOLD, 1.6) + f.met('B', 'G', 'x', 'l', GOLD, 3.6)      # исходное место x — BG
def naklon(col):
    return f.txt((36, 2.5), 'x + 3', 5.2, 4.4, col) + f.txt((36, 7.5), 'x + 3', 5.2, -2.6, col)

s = f.line('D', 'C', GREEN) + f.line('D', 'A', GREEN) + f.line('A', 'B', GREEN) + f.met('D', 'C', 'x + 6', 'v', GREEN) + f.met('A', 'D', 'x + 6', 'l', GREEN, t=.5) + f.met('A', 'B', 'x + 6', 'n', GREEN)
s += f.line('G', 'C', INK) + f.met('G', 'C', '6', 'p', INK) + xm + f.line('E', 'F', GOLD) + f.met('E', 'F', 'x', 'l', GOLD)
s += f.line('B', 'E', BLUE) + f.line('G', 'F', BLUE) + f.met('B', 'E', 'w', 'n', BLUE) + f.met('G', 'F', 'w', 'v', BLUE)
s += f.line('E', 'K', RED) + f.line('F', 'K', RED) + naklon(RED)
V['w = BE = FG, EK = FK = x + 3, сторона квадрата x + 6.'] = f.risunok(s,
    f"{cv(GOLD, 'x')} = BG, {cv(BLUE, 'w')} = BE, {cv(RED, 'x + 3')} = EK, {cv(GREEN, 'x + 6')} = BC.", verh=1)

s = f.poly('ABCD', RED, .3, 1.4) + xm + f.met('D', 'C', 'x + 6', 'v', RED) + f.met('A', 'D', 'x + 6', 'l', RED)
V['у квадрата ABCD четыре стороны по x + 6.'] = f.risunok(s, f"а) периметр {cv(RED, 'ABCD')}", verh=1)

kray = lambda pts, col, w=1.5: ''.join(f.line(a, b, col, w) for a, b in zip(pts, pts[1:] + pts[:1]))
def dliny():
    return (f.razmer('A', 'E', 'x + 6 + w', 8, INK) + f.met('G', 'F', 'w', 'v', BLUE) + f.met('G', 'C', '6', 'p', INK)
            + f.met('D', 'C', 'x + 6', 'v', GREEN) + f.met('A', 'D', 'x + 6', 'l', GREEN))
s = f.poly('AEKFGCD', VIO, .15, .3) + kray('AEKFGCD', VIO) + f.line('F', 'G', BLUE, 1.5) + f.line('E', 'F', GOLD, 1.1, True)
s += f.line('B', 'G', INK, .8, True) + f.met('E', 'F', 'x', 'l', GOLD) + dliny() + naklon(RED)
V['EF входит и в периметр AEFGCD, и в периметр EFK.'] = f.risunok(s, f"б) периметр {cv(VIO, 'AEKFGCD')}: внутри {cv(INK, 'BG')} и {cv(GOLD, 'EF')}", niz=6, verh=1)

s = f.poly('ABCD', GREEN, .3) + f.poly('BEFG', VIO, .3) + xm + f.met('D', 'C', 'x + 6', 'v', GREEN) + f.met('A', 'D', 'x + 6', 'l', GREEN)
s += f.line('B', 'E', BLUE, 1.4) + f.met('B', 'E', 'w', 'n', BLUE)
V['из квадрата ABCD со стороной x + 6 и прямоугольника BEFG со сторонами w и x.'] = f.risunok(s,
    f"в) площадь AEFGCD: {cv(GREEN, 'ABCD')} и {cv(VIO, 'BEFG')}", verh=1)

s = f.poly('AEFGCD', VIO, .15, .3) + kray('AEFGCD', VIO) + f.line('F', 'G', BLUE, 1.5) + f.line('E', 'F', GOLD, 1.5)
s += f.met('E', 'F', 'x', 'l', GOLD) + dliny()
V['стороны AEFGCD — AE = x + 6 + w'] = f.risunok(s, f"периметр {cv(VIO, 'AEFGCD')}", niz=6, verh=1)

s = f.poly('BEKFG', RED, .25, 1.3) + f.line('B', 'E', BLUE, 1.4) + f.line('G', 'F', BLUE, 1.4) + xm
s += f.met('B', 'E', 'w', 'n', BLUE) + f.met('G', 'F', 'w', 'v', BLUE) + naklon(RED)
V['стороны BE = FG = w, EK = KF = x + 3 и GB = x.'] = f.risunok(s, f"периметр {cv(RED, 'BEKFG')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2-70-1.vis.json'))
