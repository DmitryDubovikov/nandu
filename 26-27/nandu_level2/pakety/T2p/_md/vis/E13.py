"""Рисунки главы 13. Координаты — в см; y вверх. Рисунок условия и решения — набор AB = 9, BC = 8, EH = 6, EF = 5;
в сборке оба набора в своём масштабе. DE условием не задан."""
import os
from ris import *
V = {}
def chert(AB, BC, x, EF, DE, U, mw):
    PT = {'A': (0, 0), 'B': (AB, 0), 'C': (AB, BC), 'D': (0, BC), 'E': (DE, BC), 'F': (DE + EF, BC),
          'G': (DE + EF, BC - x), 'H': (DE, BC - x)}
    return Ris(PT, ['AB', 'BC', 'CD', 'DA', 'EH', 'HG', 'GF', 'AH', 'BH'], U=U, mw=mw, off={'G': (3.2, -1.2) if BC - x < 2 else (3.2, 3.4), 'H': (-3.2, 0)})
f = chert(9, 8, 6, 5, 2.4, 6, 340)
V['б) Почему других значений нет?'] = f.uslovie(mw=320)
x = f.line('E', 'H', GOLD, 1.6) + f.met('E', 'H', 'x', 'l')
s = x + f.line('F', 'G', GOLD, 1.6) + f.met('F', 'G', 'x', 'p')
V['EH = FG = x.'] = f.risunok(s, f"{cv(GOLD, 'x')} — длина EH и FG")
s = f.poly('ABH', BLUE, .4) + x + f.line('H', (2.4, 0), GREEN, 1, True) + f.txt((2.4, 0.75), 'BC − x', 7.2, 1, GREEN)
s += f.line('B', 'C', GREEN, 1) + f.met('B', 'C', 'BC', 'p', GREEN) + f.met('A', 'B', 'AB', 'n', BLUE) + f.pryamoy((2.4, 0), 'B', 'H', GREEN)
V['отрезок от E до AB равен BC ⇒ высота равна BC − x.'] = f.risunok(s, f"а) площадь {cv(BLUE, 'ABH')}")
f.pole = 14
s = f.poly('ABCD', RED, .22) + x + f.met('A', 'B', 'целое число', 'n', RED) + f.met('B', 'C', 'целое', 'p', RED) + f.txt((9, 4), 'число', 6.3, 5, RED)
V['AB и BC — целые числа с произведением 72.'] = f.risunok(s, f"площадь {cv(RED, 'ABCD')} равна 72 см²", mw=385)
f.pole = 9
s = ''.join(f.line(*p, VIO, 1.2) for p in ('AB', 'BC', 'CF', 'GH', 'ED', 'DA')) + x + f.line('F', 'G', GOLD, 1.6) + f.met('F', 'G', 'x', 'p')
V['больше периметра ABCD на два отрезка EH и FG, то есть на 2x.'] = f.risunok(s, f"край ABCFGHED: {cv(VIO, 'фиолетовые отрезки')} вместе равны периметру ABCD, ещё два отрезка по {cv(GOLD, 'x')}")
s = f.poly('EFGH', GREEN, .4) + x + f.txt((4.9, 4.9), '30 см²', col=GREEN) + f.met('E', 'F', 'EF', 'v', GREEN)
V['EF — часть стороны CD, а CD = AB ⇒ EF короче AB.'] = f.risunok(s, f"прямоугольник {cv(GREEN, 'EFGH')}")
for (AB, BC, xx, EF, DE), key in (((12, 6, 5, 6, 2.6), '12 · (6 − 5) : 2 = 6'), ((9, 8, 6, 5, 2.4), '9 · (8 − 6) : 2 = 9')):
    g = chert(AB, BC, xx, EF, DE, 5, 340 if AB == 12 else 340 * (9 * 5 + 18) / (12 * 5 + 18))
    s = g.poly('ABH', BLUE, .4) + g.line('E', 'H', GOLD, 1.6) + g.met('E', 'H', f'x = {xx}', 'l') + g.met('A', 'B', str(AB), 'n', BLUE)
    s += g.met('B', 'C', str(BC), 'p', GREEN) + g.met('E', 'F', str(EF), 'v', MUT) + g.line('H', (DE, 0), GREEN, 1, True) + g.txt((DE, (BC - xx) / 2), str(BC - xx), 2.4, 1.2, GREEN)
    V[key] = g.risunok(s, f"{cv(BLUE, 'ABH')}: основание {AB}, высота {BC} − {xx} = {BC - xx}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p_glava_13.vis.json'))
