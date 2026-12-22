"""Рисунки главы 1. Координаты — в кирпичах x: AB = 12, BC = 8; A = (0, 0), y вверх."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (12, 0), 'C': (12, 8), 'D': (0, 8), 'M': (9, 0), 'N': (9, 8), 'P': (9, 4), 'Q': (12, 4)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'MN', 'PQ'], U=5.5, mw=400, off={'P': (-3, 1.2)})
V = {}
V['б) Чему равен периметр AMND?'] = f.uslovie(mw=380)

# рамка: AB из 4 равных частей (синие), CD = AB из 3 (зелёные) — деления на 3 проходят мимо M
s = ''.join(f.line((i, 0), (i, 8), GREEN, 0.35, True) for i in (4, 8))
s += f.line('A', 'B', BLUE) + ''.join(f.zas((i, 0), col=BLUE) for i in range(0, 13, 3))
s += ''.join(f.zas((i, 0), col=GREEN) for i in (4, 8)) + f.line('D', 'C', GREEN) + ''.join(f.zas((i, 8), col=GREEN) for i in range(0, 13, 4))
s += f.razmer('A', 'B', '4 равные части', 8, BLUE) + f.razmer('D', 'C', '3 равные части', -7, GREEN)
V['точка M не попадает на его деления.'] = f.risunok(s, f"{cv(GREEN, 'Деления на 3 части')} проходят мимо точки M.", niz=5, verh=3)

xm = f.line('A', (1, 0), GOLD, 1.6) + f.txt((0.5, 0), 'x', 0.8, 4.4)      # исходное место x — у A; метки внутри чертежа — в середине клетки
s = xm + f.met('A', 'M', '9x', 'n') + f.met('M', 'B', '3x', 'n') + f.razmer('A', 'B', '12x', 9)
s += f.met('A', 'D', '8x', 'l') + f.met('B', 'Q', '4x', 'p') + f.met('Q', 'C', '4x', 'p')
G = f.setka(0, 0, 12, 8)
V['AB = 12x, BC = 8x, BQ = 4x, сетка с шагом x.'] = f.risunok(s, f"{cv(GOLD, 'x')} = AB : 12; все точки стоят в узлах сетки.", fon=G, niz=6)

s = f.poly('ABCD', BLUE, .45) + f.razmer('A', 'B', '12x', 9, BLUE) + f.met('A', 'D', '8x', 'l', BLUE) + xm
V['прямоугольник со сторонами AB = 12x и BC = 8x.'] = f.risunok(s, f"а) площадь {cv(BLUE, 'ABCD')}", fon=G, niz=6)
s = f.poly('AMND', BLUE, 0) + f.met('A', 'M', '9x', 'n', BLUE) + f.met('D', 'N', '9x', 'v', BLUE)
s += f.met('A', 'D', '8x', 'l', BLUE) + xm
V['две стороны по 9x и две стороны по 8x.'] = f.risunok(s, f"б) периметр {cv(BLUE, 'AMND')}", fon=G, niz=6)
s = f.poly('MBQP', RED, 0) + f.met('M', 'B', '3x', 'n', RED) + f.txt((10.5, 4.5), '3x', 0, 1.1, RED)
s += f.met('B', 'Q', '4x', 'p', RED) + f.txt((8.5, 2.5), '4x', 0, 1.1, RED) + xm
V['прямоугольник со сторонами MB = 3x и BQ = 4x.'] = f.risunok(s, f"периметр {cv(RED, 'MBQP')}", fon=G)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2_glava_01.vis.json'))
