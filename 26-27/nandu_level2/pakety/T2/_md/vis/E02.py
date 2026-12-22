"""Рисунки главы 2. Координаты — в сантиметрах, y вверх: AB = CD = 13, BC = 18, CG = 15, DG = 17."""
import os
from ris import *
gy = 105 / 26                                   # из CG = 15, DG = 17, CD = 13
G = (18 + (225 - gy ** 2) ** .5, gy)
PT = {'A': (0, 13), 'B': (0, 0), 'C': (18, 0), 'D': (18, 13), 'E': (13, 13), 'F': (13, 0), 'G': G}
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'EF', 'CG', 'DG'], U=4, mw=440)
V = {}
V['б) Чему равна площадь прямоугольника ABCD?'] = f.uslovie(mw=420)

ab = lambda c=GOLD: f.line('A', 'B', c, 1.3) + f.met('A', 'B', 'x', 'l', c)
cd = lambda c=GOLD: f.line('C', 'D', c, 1.5) + f.met('C', 'D', 'x', 'l', c)
dg = lambda c=BLUE: f.line('D', 'G', c, 1.3)
m_cg = lambda c=GREEN: f.txt(((18 + G[0]) / 2, gy / 2), 'x + 2', 3.5, 5, c)
m_dg = lambda c=BLUE: f.txt(((18 + G[0]) / 2, (13 + gy) / 2), 'x + 4', 5.5, -2, c)
LCG = lambda c=GREEN: f.line('C', 'G', c, 1.3) + m_cg(c)
LDG = lambda c=BLUE: dg(c) + m_dg(c)

s = cd() + f.line('C', 'G', GREEN, 1.3) + dg() + f.txt(((18 + G[0]) / 2, gy / 2), '?', 2, 5, GREEN) + f.txt(((18 + G[0]) / 2, (13 + gy) / 2), '?', 3, -2, BLUE)
V['Обозначим короткий отрезок: CD = x.'] = f.risunok(s, f"{cv(GOLD, 'CD = x')}; {cv(GREEN, 'CG')} и {cv(BLUE, 'DG')} пока не записаны через x.")

bf = f.line('B', 'F', GOLD, 1.5) + f.met('B', 'F', 'x', 'n') + f.line('F', 'C', RED, 1.5) + f.met('F', 'C', '5', 'n', RED)
V['BC = BF + FC = x + 5'] = f.risunok(ab() + cd() + bf, f"BC складывается из отрезка {cv(GOLD, 'x')} и {cv(RED, 'куска 5 см')}.", fon=f.poly('ABFE', GOLD, .12, 0))

ad = f.line('A', 'D', VIO, 1.3) + f.txt((6.5, 13), 'x + 5', 0, -1.8, VIO)
bc = f.line('B', 'C', VIO, 1.3) + f.txt((6.5, 0), 'x + 5', 0, 4.4, VIO)
V['AB = CD = x, AD = BC = x + 5, CG = x + 2, DG = x + 4.'] = f.risunok(ab() + cd() + ad + bc + LCG() + LDG(), f"{cv(GOLD, 'x')} = CD; все длины записаны через x.")

V['стороны CDG — CD = x, CG = x + 2 и DG = x + 4.'] = f.risunok(f.poly('CDG', BLUE, 0, 1.3) + f.met('C', 'D', 'x', 'l') + m_cg(BLUE) + m_dg(BLUE) + f.line('C', 'D', GOLD, 1.5), f"а) периметр {cv(BLUE, 'CDG')}")
V['стороны прямоугольника ABCD — AB = x и BC = x + 5.'] = f.risunok(f.poly('ABCD', BLUE, .35) + ab() + f.txt((6.5, 0), 'x + 5', 0, 4.4, BLUE), f"б) площадь {cv(BLUE, 'ABCD')}")
s = f.poly('ABCGD', RED, 0, 1.4) + f.line('C', 'D', LAB, .8, True) + f.met('A', 'B', 'x', 'l', RED)
s += f.txt((6.5, 13), 'x + 5', 0, -1.8, RED) + f.txt((6.5, 0), 'x + 5', 0, 4.4, RED) + m_cg(RED) + m_dg(RED)
V['из пяти отрезков AB, BC, CG, GD и DA, а отрезок CD лежит внутри.'] = f.risunok(s, f"периметр {cv(RED, 'ABCGD')}; {cv(LAB, 'CD')} в него не входит")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2_glava_02.vis.json'))
