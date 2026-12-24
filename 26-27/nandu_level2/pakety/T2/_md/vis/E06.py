"""Рисунки главы 6. Координаты — в сантиметрах; y вверх. Пример 1: x = 20, h = 12, w = 16; пример 2: x = 18, h = 12."""
import os
from ris import *
V = {}
PINK = '#ef8fd0'
# ---------- пример 1: ABCG синий, GCEF зелёный, CDE красный, ABCDEF розовый
PT = {'A': (0, 0), 'B': (20, 0), 'C': (20, 20), 'D': (36, 20), 'E': (20, 32), 'F': (0, 32), 'G': (0, 20)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DE', 'EF', 'FA', 'GC', 'CE'], U=2.3, mw=380,
        off={'B': (3.2, 3.4), 'C': (3, 4.2), 'D': (3.4, 1.2), 'E': (1.5, -2.2), 'G': (-3.4, 1.2)})
V['б) Чему равна площадь CDE?'] = f.uslovie(mw=360)
xm = f.line('A', 'B', GOLD, 1.6) + f.met('A', 'B', 'x', 'n')
de = lambda s, col: f.txt((28, 26), s, 3.4, -1.2, col)
s = xm + ''.join(f.line(*q, GOLD, 1.1) for q in ('BC', 'GC', 'AG', 'EF', 'DE', 'CD', 'CE', 'GF'))
s += f.met('B', 'C', 'x', 'p') + f.met('G', 'C', 'x', 'n') + f.met('A', 'G', 'x', 'l') + f.met('F', 'E', 'x', 'v') + de('x', GOLD)
s += f.met('C', 'D', 'w', 'n') + f.met('C', 'E', 'h', 'l') + f.met('G', 'F', 'h', 'l')
V['x = AB = BC = CG = AG = EF = DE, h = CE = GF, w = CD.'] = f.risunok(s, f"Неизвестных длин три: {cv(GOLD, 'x, h и w')}.")
s = f.poly('ABCG', BLUE, .3) + f.poly('GCEF', GREEN, .3) + f.poly('CDE', RED, .4) + xm
s += f.met('A', 'G', 'x', 'l', BLUE) + f.met('F', 'E', 'x', 'v', GREEN) + f.met('G', 'F', 'h', 'l', GREEN) + de('x', RED) + f.met('C', 'D', 'w', 'n', RED) + f.met('C', 'E', 'h', 'l', RED)
V['одна неизвестная длина только у периметра ABCG ⇒ начинаем с периметра ABCG.'] = f.risunok(s, f"В {cv(BLUE, 'ABCG')} только x, в {cv(GREEN, 'GCEF')} x и h, в {cv(RED, 'CDE')} x, h и w.")
s = f.poly('ABCDEF', PINK, 0, 1.3) + xm + f.met('B', 'C', 'x', 'p', PINK) + f.met('C', 'D', 'w', 'n', PINK) + de('x', PINK)
s += f.met('F', 'E', 'x', 'v', PINK) + f.met('G', 'F', 'h', 'l', PINK) + f.met('A', 'G', 'x', 'l', PINK)
V['AF = x + h'] = f.risunok(s, f"а) периметр {cv(PINK, 'ABCDEF')}")
s = f.poly('CDE', VIO, .4) + xm + f.met('C', 'D', 'w', 'n', VIO) + f.met('C', 'E', 'h', 'l', VIO) + f.pryamoy('C', 'D', 'E', VIO)
# Вторая половина прямоугольника достроена за пределами исходной фигуры.
ugol = (36, 32)
s += f.poly(['E', ugol, 'D'], VIO, .1, 0) + f.line('E', ugol, VIO, .65, True) + f.line(ugol, 'D', VIO, .65, True)
V['с катетами CD = w и CE = h.'] = f.risunok(s, f"б) {cv(VIO, 'CDE')} занимает половину прямоугольника со сторонами w и h")
s = f.poly('ABCG', BLUE, .3) + xm + f.met('A', 'G', 'x', 'l', BLUE) + f.met('B', 'C', 'x', 'p', BLUE) + f.met('G', 'C', 'x', 'n', BLUE)
V['У квадрата четыре стороны длины AB = x.'] = f.risunok(s, f"периметр {cv(BLUE, 'ABCG')} равен 80 см")
x20 = f.line('A', 'B', GOLD, 1.6) + f.met('A', 'B', '20', 'n')      # x найден
s = f.poly('GCEF', GREEN, .35) + x20 + f.met('G', 'C', '20', 'n', GREEN) + f.met('F', 'E', '20', 'v', GREEN) + f.met('G', 'F', 'h', 'l', GREEN) + f.met('C', 'E', 'h', 'l', GREEN)
V['две стороны длины CG = x = 20 и две стороны длины CE = h.'] = f.risunok(s, f"периметр {cv(GREEN, 'GCEF')} равен 64 см")
s = f.poly('CDE', RED, .4) + x20 + de('20', RED) + f.met('C', 'E', '12', 'l', RED) + f.met('C', 'D', 'w', 'n', RED)
V['у CDE стороны DE = x = 20, CE = h = 12 и CD = w.'] = f.risunok(s, f"периметр {cv(RED, 'CDE')} равен 48 см")

# ---------- пример 2: ABDEF синий, ABCDF красный, ABCDEF розовый, ABDF фиолетовый
R3 = 3 ** 0.5
PT = {'A': (0, 0), 'B': (18, 0), 'C': (18 + 6 * R3, 6), 'D': (18, 12), 'E': (9, 12 + 9 * R3), 'F': (0, 12)}
g = Ris(PT, ['AB', 'BD', 'DF', 'FA', 'BC', 'CD', 'DE', 'EF'], U=2.6, mw=360,
        off={'B': (2, 4.4), 'C': (3.4, 1.2), 'D': (3, -2), 'E': (0, -2.2), 'F': (-3.2, 0)})
V['б) Чему равна площадь ABDF?'] = g.uslovie(mw=340)
Cx, Ey = 18 + 6 * R3, 12 + 9 * R3
xm = g.line('A', 'B', GOLD, 1.6) + g.met('A', 'B', 'x', 'n')
ef = lambda c: g.txt((4.5, 12 + 4.5 * R3), 'x', -3, 0, c)
ed = lambda c: g.txt((13.5, 12 + 4.5 * R3), 'x', 3, 0, c)
bc = lambda c: g.txt((18 + 3 * R3, 3), 'h', 1.8, 4, c)
cd = lambda c: g.txt((18 + 3 * R3, 9), 'h', 1.8, -1.8, c)
bd = lambda c: g.met('B', 'D', 'h', 'l', c)
af = lambda c: g.met('A', 'F', 'h', 'l', c)
df = lambda c: g.met('F', 'D', 'x', 'n', c)
s = xm + ''.join(g.line(*q, GOLD, 1.1) for q in ('BD', 'DF', 'AF', 'BC', 'CD', 'DE', 'EF')) + ''.join(m(GOLD) for m in (ef, ed, bc, cd, bd, af, df))
V['x = AB = DF = DE = EF, h = BD = AF = BC = CD.'] = g.risunok(s, f"Букв две: {cv(GOLD, 'x и h')}.")
s = g.poly('ABDEF', BLUE, .25, 1.3) + xm + ''.join(m(BLUE) for m in (bd, ed, ef, af))
V['⇒ стороны AB = x, BD = h, DE = x, EF = x и AF = h.'] = g.risunok(s, f"периметр {cv(BLUE, 'ABDEF')} равен 78 см")
s = g.poly('ABCDF', RED, .25, 1.3) + xm + ''.join(m(RED) for m in (bc, cd, df, af))
V['⇒ стороны AB = x, BC = h, CD = h, DF = x и AF = h.'] = g.risunok(s, f"периметр {cv(RED, 'ABCDF')} равен 72 см")
s = g.poly('ABCDEF', PINK, 0, 1.3) + xm + ''.join(m(PINK) for m in (bc, cd, ed, ef, af))
V['AB, DE и EF равны x, а BC, CD и AF равны h.'] = g.risunok(s, f"а) периметр {cv(PINK, 'ABCDEF')}")
s = g.poly('ABDF', VIO, .4) + xm + bd(VIO)
V['в прямоугольнике ABDF стороны AB = x и BD = h.'] = g.risunok(s, f"б) площадь {cv(VIO, 'ABDF')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2_glava_06.vis.json'))
