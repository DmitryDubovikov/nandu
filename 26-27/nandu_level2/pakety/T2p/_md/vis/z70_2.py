"""Рисунки задачи T2p-70-2. Координаты — в см, y вверх: x = 3, h = 16, v = 20."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (12, 0), 'C': (37, 0), 'E': (12, 16), 'K': (21, 16), 'F': (37, 16), 'G': (37, 28)}
f = Ris(PT, ['AC', 'CG', 'AE', 'EF', 'BE', 'KG', 'BK'], U=2.5, mw=420,
        off={'E': (-1.6, -1.8), 'K': (-1.2, -1.8), 'F': (3.2, 1.2), 'G': (3.2, -0.6)})
V = {}
V['в) Чему равна площадь BKGC?'] = f.uslovie(mw=420)
xm = f.line('A', (3, 0), GOLD, 1.8) + f.txt((1.5, 0), 'x', 0, 4.4)          # исходное место x — у A
ab = lambda col: f.razmer('A', 'B', '4x', 7, col)
KW = dict(niz=5)

s = f.line('A', 'B', GOLD, .9) + f.line('F', 'G', GOLD) + f.line('E', 'K', GOLD) + xm + ab(GOLD)
s += f.met('F', 'G', '4x', 'p') + f.met('E', 'K', '3x', 'v')
s += ''.join(f.line(a, b, VIO) for a, b in ('BE', 'CF', 'KF'))
s += f.met('B', 'E', 'h', 'p', VIO, t=.62) + f.met('C', 'F', 'h', 'p', VIO) + f.met('K', 'F', 'h', 'n', VIO)
V['AB = FG = 4x, EK = 3x, BE = CF = KF = h.'] = f.risunok(s, f"{cv(GOLD, 'x')} = AB : 4; {cv(VIO, 'h')} = BE = CF = KF", **KW)

s = ''.join(f.line(a, b, GREEN, 1.3) for a, b in ('EK', 'GC', 'CA')) + f.line('A', 'E', BLUE, 1.5) + f.line('K', 'G', RED, 1.5)
V['а стороны AE и KG наклонные.'] = f.risunok(s + xm, f"а) периметр AEKGC: {cv(BLUE, 'AE')} и {cv(RED, 'KG')} наклонные")

s = f.poly('ABE', BLUE, .3, .6) + f.line('A', 'E', BLUE, 1.6) + f.line('K', 'G', RED, 1.6) + f.txt((29, 22), '?', -3, -.8, RED, 3.8)
V['равны ли треугольники ABE и GFK: тогда KG = AE.'] = f.risunok(s + xm, f"{cv(BLUE, 'AE')} входит в данный периметр ABE, {cv(RED, 'KG')} не входит ни в один")

s = f.poly('ABE', BLUE, .35) + f.poly('GFK', RED, .35) + f.pryamoy('B', 'A', 'E', LAB, 2) + f.pryamoy('F', 'K', 'G', LAB, 2)
s += ab(BLUE) + f.met('B', 'E', 'h', 'p', BLUE, t=.62) + f.met('F', 'G', '4x', 'p', RED) + f.met('K', 'F', 'h', 'n', RED) + xm
V['AB = GF = 4x и BE = FK = h.'] = f.risunok(s, f"катеты {cv(BLUE, 'ABE')} и {cv(RED, 'GFK')} одинаковые", **KW)

s = f.poly('BCFE', GREEN, .25) + f.poly('ABE', BLUE, .35) + f.poly('GFK', RED, .35) + xm
V['на прямоугольник BCFE и треугольники ABE и GFK.'] = f.risunok(
    s, f"б) площадь AEKGC: {cv(BLUE, 'ABE')}, {cv(GREEN, 'BCFE')} и {cv(RED, 'GFK')}")

s = f.poly('BCFK', GREEN, .3) + f.poly('GFK', RED, .35) + f.met('B', 'C', '3x + h', 'n', GREEN)
s += f.met('K', 'F', 'h', 'n', GREEN) + f.met('C', 'F', 'h', 'p', GREEN) + f.met('F', 'G', '4x', 'p', RED) + xm
V['на трапецию BCFK и треугольник GFK.'] = f.risunok(s, f"в) площадь BKGC: {cv(GREEN, 'BCFK')} и {cv(RED, 'GFK')}")

s = f.poly('BCFE', GREEN, .25) + f.poly('ABE', BLUE, .35) + f.line('B', 'E', GOLD, 1.8) + f.met('B', 'E', 'BE', 'p', GOLD, t=.62) + xm
V['а на краю AEFC отрезка BE нет.'] = f.risunok(s, f"куски {cv(BLUE, 'ABE')} и {cv(GREEN, 'BCFE')}, общий отрезок {cv(GOLD, 'BE')}")

s = f.poly('BCFE', GREEN, .25) + f.met('B', 'C', '3x + 16', 'n', GREEN) + f.met('C', 'F', '16', 'p', GREEN) + xm
V['BC = EF = 3x + h = 3x + 16 и CF = BE = 16.'] = f.risunok(s, f"периметр {cv(GREEN, 'BCFE')}")

s = f.poly('ABE', BLUE, .3) + f.razmer('A', 'B', '12', 7, BLUE) + f.met('B', 'E', '16', 'p', BLUE, t=.62) + f.met('A', 'E', 'v', 'l', BLUE) + xm
V['AB = 4x = 12, BE = 16 и AE = v.'] = f.risunok(s, f"периметр {cv(BLUE, 'ABE')}", **KW)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p-70-2.vis.json'))
