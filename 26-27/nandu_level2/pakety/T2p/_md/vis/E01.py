"""Рисунки главы 1. Координаты — в кирпичах x: AB = 15, BC = 12; A = (0, 0), y вверх."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (15, 0), 'C': (15, 12), 'D': (0, 12), 'E': (12, 0), 'F': (10, 12), 'G': (15, 6)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'FG', 'EG'], U=4.4, mw=400)
V = {}
V['б) Чему равна площадь FCG?'] = f.uslovie(mw=380)

# рамка: AB из 5 равных частей (синие), CD из 3 (зелёные) — деления не совпадают
s = ''.join(f.line((i, 0), (i, 12), BLUE, 0.35, True) for i in (3, 6, 9))
s += f.line('A', 'B', BLUE) + ''.join(f.zas((i, 0), col=BLUE) for i in range(0, 16, 3))
s += f.line('D', 'C', GREEN) + ''.join(f.zas((i, 12), col=GREEN) for i in range(0, 16, 5))
s += f.razmer('A', 'B', '5 равных частей', 8, BLUE) + f.razmer('D', 'C', '3 равные части', -7, GREEN)
s += f.line((12, 0), (12, 12), BLUE, 0.35, True)
V['точка F не попадает на его деления.'] = f.risunok(s, f"{cv(BLUE, 'Деления AB')} проходят мимо точки F.", niz=5, verh=3)

xm = f.line('A', (1, 0), GOLD, 1.6) + f.txt((0.5, 0), 'x', 0.8, 4.4)      # исходное место x — у A
s = xm + f.met('A', 'E', '12x', 'n') + f.met('E', 'B', '3x', 'n') + f.razmer('A', 'B', '15x', 9)
s += f.met('D', 'F', '10x', 'v') + f.met('F', 'C', '5x', 'v') + f.met('A', 'D', '12x', 'l')
s += f.met('B', 'G', '6x', 'p') + f.met('G', 'C', '6x', 'p')
G = f.setka(0, 0, 15, 12)
V['AB = 15x, BC = 12x, сетка с шагом x.'] = f.risunok(s, f"{cv(GOLD, 'x')} = AB : 15; все точки стоят в узлах сетки.", fon=G, niz=6)

s = f.poly('ABCD', BLUE, 0) + f.met('A', 'B', '15x', 'n', BLUE) + f.met('D', 'C', '15x', 'v', BLUE)
s += f.met('B', 'C', '12x', 'p', BLUE, t=.25) + f.met('A', 'D', '12x', 'l', BLUE) + xm
V['две стороны по 15x и две стороны по 12x.'] = f.risunok(s, f"а) периметр {cv(BLUE, 'ABCD')}", fon=G)
s = f.poly('FCG', BLUE, .45) + f.met('F', 'C', '5x', 'v', BLUE) + f.met('G', 'C', '6x', 'p', BLUE) + xm
V['с катетами FC = 5x и GC = 6x.'] = f.risunok(s, f"б) площадь {cv(BLUE, 'FCG')}", fon=G)
s = f.poly('EBG', RED, .35) + f.met('E', 'B', '3x', 'n', RED) + f.met('B', 'G', '6x', 'p', RED) + xm
V['с катетами EB = 3x и BG = 6x.'] = f.risunok(s, f"треугольник {cv(RED, 'EBG')}", fon=G)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p_glava_01.vis.json'))
