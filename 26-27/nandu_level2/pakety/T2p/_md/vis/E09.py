"""Рисунки главы 9. Координаты — в сантиметрах, y вверх; цвет длины: x золотой, w зелёный, v синий."""
import os
from ris import *
V = {}
# ——— Пример 1: прямоугольник ABCD 23 × 15, BE = CF = 8 ———
f = Ris({'A': (0, 15), 'B': (0, 0), 'C': (23, 0), 'D': (23, 15), 'E': (8, 0), 'F': (23, 8)},
        ['AB', 'BC', 'CD', 'DA', 'AE', 'EF'], U=3.4, mw=420, off={'A': (-3.2, -1.6), 'B': (-3.2, 4), 'C': (3.2, 4), 'D': (3.2, -1.6)})
V['б) Чему равна площадь AEFD?'] = f.uslovie(mw=390)
ug = f.pryamoy('B', 'A', 'E') + f.pryamoy('C', 'E', 'F')
fon2 = f.poly('ABE', VIO, .14, 0) + f.poly('ECF', VIO, .14, 0)
par = (f.line('A', 'B', GOLD, 1.3) + f.line('E', 'C', GOLD, 1.3) + f.line('B', 'E', GREEN, 1.3) + f.line('C', 'F', GREEN, 1.3)
       + f.line('A', 'E', BLUE, 1.3) + f.line('E', 'F', BLUE, 1.3))
V['S(ABE) = S(ECF)'] = f.risunok(par + ug, f"Одним цветом — равные стороны: {cv(GOLD, 'AB = EC')}, {cv(GREEN, 'BE = CF')}, {cv(BLUE, 'AE = EF')}.", fon=fon2)
bx = f.met('A', 'B', 'x', 'l') + f.met('E', 'C', 'x', 'n')
bw = f.met('B', 'E', 'w', 'n', GREEN) + f.met('C', 'F', 'w', 'p', GREEN)
bv = f.txt((4, 7.5), 'v', 3, 0, BLUE) + f.txt((15.5, 4), 'v', -1.5, -1.6, BLUE)
V['x = AB = EC, w = BE = CF, v = AE = EF.'] = f.risunok(par + ug + bx + bw + bv, fon=fon2)
s = f.poly('AEFD', BLUE, 0, 1.2) + bv + f.met('D', 'F', '7', 'p', BLUE) + f.met('A', 'D', 'w + x', 'v', BLUE)
V['две наклонные AE = EF = v, FD = 7 и DA = w + x.'] = f.risunok(s, f"а) периметр {cv(BLUE, 'AEFD')}")
s = f.poly('AEFD', BLUE, .35) + f.poly('ABE', VIO, .3) + f.poly('ECF', VIO, .3) + bx + bw
V['прямоугольник ABCD без равных треугольников ABE и ECF.'] = f.risunok(s, f"б) площадь {cv(BLUE, 'AEFD')}; {cv(VIO, 'ABE и ECF')} вычитаем")

# ——— Пример 2: квадраты 24 и 10 с общей вершиной C ———
g = Ris({'A': (0, 24), 'B': (0, 0), 'C': (24, 0), 'D': (24, 24), 'E': (34, 0), 'F': (34, 10), 'G': (24, 10)},
        ['AB', 'BE', 'CD', 'DA', 'EF', 'FG', 'BG', 'DE'], U=2.5, mw=420,
        off={'A': (-3.2, -1.6), 'B': (-3.2, 4), 'C': (0, 4.4), 'D': (3.2, -1.6), 'E': (3.2, 4), 'F': (3.2, -1.2), 'G': (-2.8, -1.6)})
V['б) Чему равна площадь BEFG?'] = g.uslovie(mw=390)
ug = g.pryamoy('C', 'B', 'G') + g.pryamoy('C', 'D', 'E')
fon2 = g.poly('BCG', VIO, .2, 0) + g.poly('DCE', VIO, .2, 0)
# CD и CG лежат на одной прямой: катет CG рисуется чуть левее, CD чуть правее
kat = (g.line('B', 'C', GOLD, 1.3) + g.line((24.25, 0), (24.25, 24), GOLD, 1.1) + g.line((23.7, 0), (23.7, 10), GREEN, 1.1)
       + g.line('C', 'E', GREEN, 1.3))
nak = g.line('B', 'G', BLUE, 1.3) + g.line('D', 'E', BLUE, 1.3)
V['у прямоугольных треугольников BCG и DCE одинаковые катеты ⇒ треугольники равны ⇒ равны и наклонные.'] = g.risunok(
    kat + nak + ug, f"Одним цветом — равные стороны: {cv(GOLD, 'BC = DC')}, {cv(GREEN, 'CG = CE')}, {cv(BLUE, 'BG = DE')}.", fon=fon2)
bx = g.met('B', 'C', 'x', 'n') + g.txt((24, 17), 'x', -2.6, 1)
bw = g.met('C', 'E', 'w', 'n', GREEN) + g.txt((24, 5), 'w', -3.2, 1.6, GREEN)
bv = g.txt((12, 5), 'v', -1, -1.8, BLUE) + g.txt((27, 16.8), 'v', 3, 0, BLUE)
V['x = BC = DC, w = CG = CE, v = BG = DE.'] = g.risunok(kat + nak + ug + bx + bw + bv, fon=fon2)
s = g.poly('ABGD', BLUE, 0, 1.2) + g.met('A', 'B', 'x', 'l', BLUE) + g.met('A', 'D', 'x', 'v', BLUE) + g.txt((12, 5), 'v', -1, -1.8, BLUE) + g.txt((24, 17), 'x − w', -5.4, 1, BLUE)
V['наклонная BG = v и GD = CD − CG = x − w.'] = g.risunok(s, f"а) периметр {cv(BLUE, 'ABGD')}")
s = g.poly('BEFG', BLUE, .35) + g.line('C', 'G', GREEN, 1.2) + g.pryamoy('C', 'B', 'G') + g.razmer('B', 'E', '34', 7.5, BLUE)
s += g.txt((24, 5), 'w', -3, 1.2, GREEN) + g.met('G', 'F', 'w', 'v', BLUE, t=.78)
V['с основаниями BE = 34 и GF = w и высотой CG = w.'] = g.risunok(s, f"б) площадь {cv(BLUE, 'BEFG')}", niz=4)
s = g.line('B', 'C', RED, 1.4) + g.line('C', 'G', RED, 1.4) + g.line('B', 'G', BLUE, 1.4) + g.line('C', 'E', RED, .9, True)
s += g.razmer('B', 'E', '34', 7.5, RED) + g.txt((12, 5), 'v', -1, -1.8, BLUE)
V['катеты BC и CG вместе равны BC + CE = BE = 34.'] = g.risunok(s, f"периметр BCG: {cv(RED, 'BC + CG = BE')} и {cv(BLUE, 'BG')}", niz=4)
s = g.poly('ABED', GOLD, 0, 1.3) + g.line('D', 'E', BLUE, 1.4) + g.met('A', 'B', 'x', 'l') + g.met('A', 'D', 'x', 'v') + g.razmer('B', 'E', '34', 7.5) + g.txt((27, 16.8), '26', 4, 0, BLUE)
V['AB = AD = x, BE = 34 и наклонная DE = v = 26.'] = g.risunok(s, f"периметр ABED: {cv(BLUE, 'DE = BG')}", niz=4)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p_glava_09.vis.json'))
