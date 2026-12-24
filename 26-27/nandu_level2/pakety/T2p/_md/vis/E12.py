"""Рисунки главы 12. Координаты — в сантиметрах; y вверх. Пример 1: x = 14, w = 18, h = 11; пример 2: x = 34, w = 16, h = 30."""
import os
from ris import *
V = {}
PINK = '#ef8fd0'
# ---------- пример 1: ABCD синий, ADE красный, AEFG зелёный, CDGF фиолетовый, BCDGFE розовый
PT = {'A': (0, 0), 'B': (28, 0), 'C': (28, 14), 'D': (0, 14), 'E': (18, 0), 'F': (18, -11), 'G': (0, -11)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DG', 'GF', 'EF', 'DE', 'CF'], U=2.6, mw=380, off={'A': (-3.4, 1.2), 'B': (3.4, 1.2), 'E': (2.7, 4.3), 'F': (3, 4.2)})
V['б) Чему равна площадь CDGF?'] = f.uslovie(mw=360)
xm = f.line('B', 'C', GOLD, 1.6) + f.met('B', 'C', 'x', 'p')
def m1(cx=GOLD, cw=GOLD, ch=GOLD, x2=True, w=True, h=True):
    s = xm
    if x2: s += f.met('D', 'C', '2x', 'v', cx)
    if w: s += f.met('A', 'E', 'w', 'n', cw)
    if h: s += f.met('A', 'G', 'h', 'l', ch)
    return s
s = f.line('A', 'E', GOLD, 1.1) + f.line('A', 'G', GOLD, 1.1) + m1()
V['x = BC = AD, AB = CD = 2x, w = AE, h = AG.'] = f.risunok(s, f"Неизвестных длин три: {cv(GOLD, 'x, w и h')}.")
s = f.poly('ABCD', BLUE, .22) + f.poly('AEFG', GREEN, .3) + f.poly('ADE', RED, .4) + m1(BLUE, GREEN, GREEN) + f.met('A', 'D', 'x', 'l', BLUE)
V['одна неизвестная длина только у периметра ABCD ⇒ начинаем с периметра ABCD.'] = f.risunok(s, f"В {cv(BLUE, 'ABCD')} только x, в {cv(RED, 'ADE')} x и w, в {cv(GREEN, 'AEFG')} w и h.")
s = f.poly(['B', 'C', 'D', 'G', 'F', 'E'], PINK, 0, 1.3) + xm + f.met('D', 'C', '2x', 'v', PINK) + f.met('G', 'F', 'w', 'n', PINK) + f.met('A', 'G', 'h', 'l', PINK) + f.met('A', 'D', 'x', 'l', PINK)
s += f.met('E', 'F', 'h', 'l', PINK) + f.met('E', 'B', '2x − w', 'n', PINK, t=.76)
V['EB = 2x − w, DG = x + h'] = f.risunok(s, f"а) периметр {cv(PINK, 'BCDGFE')}")
s = f.poly('CDGF', VIO, .4) + xm + f.met('D', 'C', '2x', 'v', VIO) + f.met('G', 'F', 'w', 'n', VIO) + f.met('A', 'D', 'x', 'l', VIO) + f.met('A', 'G', 'h', 'l', VIO)
V['Основания CD = 2x и GF = w; угол D прямоугольника ABCD прямой ⇒ высота DG = x + h.'] = f.risunok(s, f"б) площадь {cv(VIO, 'CDGF')}")
s = f.poly('ABCD', BLUE, .3) + xm + f.met('D', 'C', '2x', 'v', BLUE)
V['две стороны BC = x и две стороны AB = 2x.'] = f.risunok(s, f"периметр {cv(BLUE, 'ABCD')} равен 84 см")
x14 = f.line('B', 'C', GOLD, 1.6) + f.met('B', 'C', '14', 'p')      # x найден
s = f.poly('ADE', RED, .4) + x14 + f.met('A', 'D', '14', 'l', RED) + f.met('A', 'E', 'w', 'n', RED) + f.pryamoy('A', 'D', 'E', RED)
V['с катетами AD = 14 и AE = w.'] = f.risunok(s, f"площадь {cv(RED, 'ADE')} равна 126 см²")
s = f.poly('AEFG', GREEN, .35) + x14 + f.met('A', 'D', '14', 'l') + f.met('A', 'E', '18', 'n', GREEN) + f.met('A', 'G', 'h', 'l', GREEN)
V['две стороны AE = w = 18 и две стороны AG = h.'] = f.risunok(s, f"периметр {cv(GREEN, 'AEFG')} равен 58 см")

# ---------- пример 2: AECD синий, EBC красный, ABCD зелёный, EBFC фиолетовый
PT = {'A': (0, 0), 'E': (34, 0), 'B': (50, 0), 'F': (50, 30), 'C': (34, 30), 'D': (0, 30)}
g = Ris(PT, ['AB', 'BF', 'FD', 'DA', 'EC', 'BC'], U=1.5, mw=380)
V['б) Чему равна площадь четырёхугольника ABCD?'] = g.uslovie(mw=360)
xm = g.line('A', 'E', GOLD, 1.6) + g.met('A', 'E', 'x', 'n')
bc = lambda col: g.txt((42, 15), 'x', 3, -.6, col)
s = xm + g.line('E', 'B', GOLD) + g.line('E', 'C', GOLD) + g.line('B', 'C', GOLD) + g.met('E', 'B', 'w', 'n') + g.met('E', 'C', 'h', 'l') + bc(GOLD) + g.met('D', 'C', 'x', 'v')
V['x = AE = BC = CD, w = EB, h = EC.'] = g.risunok(s, f"Букв три: {cv(GOLD, 'x, w и h')}.")
s = g.poly('EBFC', VIO, .4) + xm + g.met('E', 'B', 'w', 'n', VIO) + g.met('B', 'F', 'h', 'p', VIO)
V['в прямоугольнике EBFC стороны EB = w и EC = h.'] = g.risunok(s, f"а) периметр {cv(VIO, 'EBFC')}")
s = g.poly('ABCD', GREEN, .3) + xm + g.met('E', 'B', 'w', 'n', GREEN) + g.met('D', 'C', 'x', 'v', GREEN) + g.met('A', 'D', 'h', 'l', GREEN)
V['Основания AB = x + w и CD = x; угол A прямоугольника AECD прямой ⇒ высота AD = h.'] = g.risunok(s, f"б) площадь {cv(GREEN, 'ABCD')}")
s = g.poly('AECD', BLUE, .3) + xm + g.met('D', 'C', 'x', 'v', BLUE) + g.met('A', 'D', 'h', 'l', BLUE) + g.met('E', 'C', 'h', 'l', BLUE)
V['⇒ две стороны AE = x и две стороны EC = h.'] = g.risunok(s, f"периметр {cv(BLUE, 'AECD')} равен 128 см")
s = g.poly('EBC', RED, .4) + xm + g.met('E', 'B', 'w', 'n', RED) + g.met('E', 'C', 'h', 'l', RED) + bc(RED)
V['⇒ стороны EB = w, BC = x и EC = h.'] = g.risunok(s, f"периметр {cv(RED, 'EBC')} равен 80 см")
s = g.poly('ABCD', GREEN, 0, 1.3) + xm + g.met('E', 'B', 'w', 'n', GREEN) + bc(GREEN) + g.met('D', 'C', 'x', 'v', GREEN) + g.met('A', 'D', 'h', 'l', GREEN)
V['⇒ стороны AB = x + w, BC = x, CD = x и AD = h.'] = g.risunok(s, f"периметр {cv(GREEN, 'ABCD')} равен 148 см")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p_glava_12.vis.json'))
