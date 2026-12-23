"""Рисунки главы 7. Координаты — в кирпичах x: KL = 6, LM = 5; K = (0, 0), y вверх."""
import os
from ris import *
PT = {'K': (0, 0), 'L': (6, 0), 'M': (6, 5), 'N': (0, 5), 'E': (2, 0), 'F': (6, 3), 'G': (3, 5)}
f = Ris(PT, ['KL', 'LM', 'MN', 'NK', 'EF', 'EG'], U=10, mw=380, off={'E': (0, 5.4)})
V = {}
V['б) Какую долю площади KLMN составляет площадь KEGN?'] = f.uslovie(mw=360)
G = f.setka(0, 0, 6, 5)
xm = f.line('K', (1, 0), GOLD, 1.6) + f.txt((0.5, 0), 'x', 0, 4.4)      # исходное место x — у K

# рамка: KL из 3 равных частей (синие), MN из 2 (зелёные) — точка G между синими делениями
s = ''.join(f.line((i, 0), (i, 5), BLUE, 0.35, True) for i in (2, 4))
s += f.line('K', 'L', BLUE) + ''.join(f.zas((i, 0), col=BLUE) for i in (0, 2, 4, 6))
s += f.line('N', 'M', GREEN) + ''.join(f.zas((i, 5), col=GREEN) for i in (0, 3, 6))
s += f.razmer('K', 'L', '3 равные части', 8, BLUE) + f.razmer('N', 'M', '2 равные части', -7, GREEN)
V['точка G не попадает на его деления.'] = f.risunok(s, f"{cv(BLUE, 'Деления KL')} проходят мимо точки G.", niz=5, verh=3)

s = xm + f.razmer('K', 'E', '2x', 8.5) + f.met('E', 'L', '4x', 'n') + f.razmer('K', 'L', '6x', 15.5)
s += f.met('N', 'G', '3x', 'v') + f.met('G', 'M', '3x', 'v') + f.met('K', 'N', '5x', 'l')
s += f.met('L', 'F', '3x', 'p') + f.met('F', 'M', '2x', 'p')
V['KL = 6x, LM = 5x, сетка с шагом x.'] = f.risunok(
    s, f"{cv(GOLD, 'x')} = KL : 6; все точки стоят в узлах сетки.", fon=G, niz=13)

s = f.poly('ELF', BLUE, .45) + f.met('E', 'L', '4x', 'n', BLUE) + f.met('L', 'F', '3x', 'p', BLUE) + xm
V['с катетами EL = 4x и LF = 3x.'] = f.risunok(s, f"а) площадь {cv(BLUE, 'ELF')}", fon=G)
s = f.poly('KEGN', GREEN, .4) + f.razmer('K', 'E', '2x', 8.5, GREEN) + f.met('N', 'G', '3x', 'v', GREEN)
s += f.met('K', 'N', '5x', 'l', GREEN) + f.pryamoy('K', 'N', 'E') + f.pryamoy('N', 'K', 'G')
V['основания KE = 2x и NG = 3x, высота KN = 5x.'] = f.risunok(s, f"б) площадь {cv(GREEN, 'KEGN')}", fon=G, niz=6)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp_glava_07.vis.json'))
