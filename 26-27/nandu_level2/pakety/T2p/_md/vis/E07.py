"""Рисунки главы 7. Координаты — в см, y вверх. Пример 1: x = 4, BC = 10. Пример 2: x = 4, CH = 15."""
import os
from ris import *
V = {}
PINK = '#f78fc8'

# ——— Пример 1: ABCD, квадрат EFGH, HGKL, треугольник CFG ———
PT = {'A': (0, 0), 'B': (36, 0), 'C': (36, 10), 'D': (0, 10), 'E': (8, 10), 'F': (24, 10), 'G': (24, 26), 'H': (8, 26),
      'K': (24, 36), 'L': (8, 36)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'EH', 'FG', 'GH', 'CG', 'GK', 'KL', 'LH'], U=2.3, mw=400,
        off={'C': (3.2, 0.2), 'D': (-3.2, 0.2), 'E': (0, 4.6), 'F': (0, 4.6), 'G': (3.4, 0), 'H': (-3.4, 1.2),
             'K': (3, -1), 'L': (-3, -1)})
V['б) Чему равна площадь всей фигуры?'] = f.uslovie(mw=400)
xm = f.line('D', (4, 10), GOLD, 1.6) + f.txt((2, 10), 'x', 0, -1.8)       # исходное место x — у D
KRAY = 'ABCGKLHEDA'
kray = lambda col=LAB, w=1.4: ''.join(f.line(a, b, col, w) for a, b in zip(KRAY, KRAY[1:]))
kuski = (f.poly('ABCD', BLUE, .22, .3) + f.poly('EFGH', VIO, .28, .3) + f.poly('HGKL', GREEN, .22, .3) + f.poly('CFG', RED, .28, .3))

s = f.razmer('A', 'B', '9x', 6, MUT) + f.line('D', 'E', PINK) + f.line('E', 'F', VIO) + f.line('F', 'C', RED)
s += f.line('D', (4, 10), GOLD, 1.8) + f.txt((2, 10), 'x', 0, -1.8) + f.txt((4, 10), '2x', 0, 4.6, PINK)
s += f.txt((16, 10), '4x', 0, 4.6, VIO) + f.txt((30, 10), '3x', 0, 4.6, RED)
s += f.met('E', 'H', '4x', 'l', VIO) + f.met('H', 'G', '4x', 'n', VIO) + f.met('F', 'G', '4x', 'l', VIO) + f.met('L', 'K', '4x', 'v', VIO)
s += ''.join(f.line(a, b, BLUE) for a, b in ('BC', 'AD', 'GK', 'HL'))
s += f.txt((36, 4), 'BC', 4.4, 0, BLUE) + f.txt((0, 4), 'BC', -4.4, 0, BLUE) + f.txt((24, 31), 'BC', 4.4, 1, BLUE) + f.txt((8, 31), 'BC', -4.4, 1, BLUE)
s += f.line('C', 'G', LAB) + f.txt((30, 18), 'CG', 5, 0, LAB)
V['четыре отрезка длины BC и наклонная CG.'] = f.risunok(
    s, f"{cv(GOLD, 'x')} = EF : 4; {cv(BLUE, 'синие')} отрезки равны BC; {cv(LAB, 'наклонная')} — CG.", niz=3)

vn = ''.join(f.line(a, b, LAB, .7, True) for a, b in ('EF', 'FC', 'FG', 'GH'))
V['EF, FC, FG и GH не входят.'] = f.risunok(
    vn + kray() + xm, f"{cv(LAB, 'Край фигуры')} — сплошная линия, {cv(LAB, 'отрезки внутри')} — пунктир.", fon=kuski)

s = kuski + f.txt((18, 3.5), 'ABCD', 0, 0, BLUE, 3.6) + f.txt((16, 17.5), 'EFGH', 0, 0, VIO, 3.6)
s += f.txt((16, 30.5), 'HGKL', 0, 0, GREEN, 3.6) + f.txt((27.6, 14), 'CFG', 0, 0, RED, 3.2) + xm
V['всех четырёх кусков ABCD, EFGH, HGKL и CFG.'] = f.risunok(s, 'б) площадь всей фигуры')

s = f.poly('CFG', RED, .4) + f.txt((30, 10), '3x', 0, 4.6, RED) + f.met('F', 'G', '4x', 'l', RED) + xm
s += f.pryamoy('F', 'C', 'G', RED, 2)
V['с катетами FC = 3x и FG = 4x.'] = f.risunok(s, f"треугольник {cv(RED, 'CFG')}")

s = f.poly('CFG', RED, 0) + f.txt((30, 10), '12', 0, 4.6, RED) + f.met('F', 'G', '16', 'l', RED)
s += f.line('C', 'G', LAB, 1.4) + f.txt((30, 18), 'CG', 5, 0, LAB) + xm
V['FC = 3x = 12, FG = 4x = 16 и CG.'] = f.risunok(s, f"периметр {cv(RED, 'CFG')}: неизвестна только сторона {cv(LAB, 'CG')}")

s = f.poly('ABCD', BLUE, .35) + f.met('A', 'B', '36', 'n', BLUE) + f.txt((36, 4), 'BC', 4.4, 0, BLUE) + xm
V['AB = 9x = 36 и BC.'] = f.risunok(s, f"прямоугольник {cv(BLUE, 'ABCD')}")

# ——— Пример 2: ABC с высотой CH, прямоугольник BDEH ———
PT = {'A': (0, 8), 'B': (28, 8), 'C': (8, 23), 'D': (28, 0), 'E': (8, 0), 'H': (8, 8)}
g = Ris(PT, ['AB', 'BC', 'CA', 'CH', 'BD', 'DE', 'EH'], U=3, mw=400,
        off={'A': (-3.2, 1.2), 'B': (3.2, 1), 'H': (-2.6, 4.4), 'D': (3, 3.4), 'E': (-3, 3.4)})
V['б) Чему равна площадь ACBDEH?'] = g.uslovie(mw=400)
xm = g.line('A', (4, 8), GOLD, 1.6) + g.txt((2, 8), 'x', 0, 4.4)          # исходное место x — у A
vys = g.line('H', 'C', VIO) + g.met('H', 'C', 'h', 'p', VIO, t=.4)

s = g.line('A', 'H', PINK) + g.line('B', 'D', PINK) + g.line('H', 'E', PINK) + g.line('H', 'B', BLUE) + g.line('E', 'D', BLUE)
s += xm + g.met('A', 'H', '2x', 'v', PINK, t=.55) + g.met('B', 'D', '2x', 'p', PINK, t=.6) + g.met('H', 'E', '2x', 'p', PINK)
s += g.met('H', 'B', '5x', 'v', BLUE) + g.met('E', 'D', '5x', 'n', BLUE) + vys
V['BH = DE = 5x, высота CH = h.'] = g.risunok(s, f"{cv(GOLD, 'x')} = AH : 2; {cv(VIO, 'h')} = CH")

s = ''.join(g.line(a, b, BLUE, 1.3) for a, b in ('BD', 'DE', 'EH', 'HA')) + g.line('A', 'C', GREEN, 1.3) + g.line('C', 'B', GREEN, 1.3)
s += xm + g.met('A', 'H', '2x', 'v', BLUE, t=.55) + g.met('B', 'D', '2x', 'p', BLUE, t=.6) + g.met('H', 'E', '2x', 'p', BLUE) + g.met('E', 'D', '5x', 'n', BLUE)
V['периметр ABC без стороны AB = 7x.'] = g.risunok(s, f"а) периметр ACBDEH; {cv(GREEN, 'AC и CB')} — стороны ABC")

s = g.poly('ABC', GREEN, .3) + g.poly('BDEH', BLUE, .3) + vys + xm + g.met('E', 'D', '5x', 'n', BLUE) + g.met('B', 'D', '2x', 'p', BLUE, t=.6)
s += g.txt((18, 8), 'AB = 7x', 0, -1.8, GREEN)
V['прямоугольника BDEH со сторонами 5x и 2x.'] = g.risunok(s, f"б) площадь ACBDEH: {cv(GREEN, 'ABC')} и {cv(BLUE, 'BDEH')}")


def vnutr(tri, d=0.75):
    """Контур треугольника, сдвинутый внутрь на d: у общего отрезка CH видны две линии, по одной от каждого куска."""
    P = [PT[q] for q in tri]
    a = [((P[1][0] - P[2][0]) ** 2 + (P[1][1] - P[2][1]) ** 2) ** .5, ((P[0][0] - P[2][0]) ** 2 + (P[0][1] - P[2][1]) ** 2) ** .5,
         ((P[0][0] - P[1][0]) ** 2 + (P[0][1] - P[1][1]) ** 2) ** .5]
    c = [sum(a[i] * P[i][j] for i in range(3)) / sum(a) for j in (0, 1)]
    S2 = abs((P[1][0] - P[0][0]) * (P[2][1] - P[0][1]) - (P[2][0] - P[0][0]) * (P[1][1] - P[0][1]))
    k = 1 - d / (S2 / sum(a))
    return [(c[0] + (p[0] - c[0]) * k, c[1] + (p[1] - c[1]) * k) for p in P]


s = g.poly(vnutr('ACH'), LAB, .12, 1.1) + g.poly(vnutr('BCH'), RED, .2, 1.1)
s += g.txt((5.3, 11.2), '40', 0, 0, LAB, 3.6) + g.txt((14, 11.2), '60', 0, 0, RED, 3.6) + xm
V['а на краю треугольника ABC отрезка CH нет.'] = g.risunok(
    s, f"Периметры {cv(LAB, 'ACH (40)')} и {cv(RED, 'BCH (60)')}.")

s = g.poly('BCH', RED, .35) + g.met('H', 'B', '5x', 'n', RED) + g.line('H', 'C', VIO) + g.met('H', 'C', '15', 'p', VIO, t=.4)
s += g.pryamoy('H', 'B', 'C', RED, 2) + xm
V['с катетами BH = 5x и CH = 15.'] = g.risunok(s, f"треугольник {cv(RED, 'BCH')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p_glava_07.vis.json'))
