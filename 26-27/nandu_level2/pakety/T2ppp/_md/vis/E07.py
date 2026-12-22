"""Рисунки главы 7. Координаты — в кирпичах x: RS = 6, ST = 4, EF = 4, EH = 3; R = (0, 0), y вверх."""
import os
from ris import *
PT = {'R': (0, 0), 'S': (6, 0), 'T': (6, 4), 'U': (0, 4), 'E': (1, 0), 'F': (5, 0), 'G': (5, 3), 'H': (1, 3)}
f = Ris(PT, ['RS', 'ST', 'TU', 'UR', 'EH', 'HG', 'GF', 'UH', 'GT'], U=11, mw=400,
        off={'H': (3, 4.4), 'G': (-3, 4.4)})
V = {}
V['б) Чему равен периметр EFGH?'] = f.uslovie(mw=380)
G = f.setka(0, 0, 6, 4)
xm = f.line('R', 'E', GOLD, 1.6) + f.txt((0.5, 0), 'x', 0, 4.4)      # исходное место x — RE

# рамка: RS из 3 равных частей (синие), точки E и F между делениями
s = ''.join(f.line((i, 0), (i, 4), BLUE, 0.35, True) for i in (2, 4))
s += f.line('R', 'S', BLUE) + ''.join(f.zas((i, 0), col=BLUE) for i in (0, 2, 4, 6))
s += f.razmer('R', 'S', '3 равные части', 8, BLUE)
V['точки E и F не попадают на его деления.'] = f.risunok(s, f"{cv(BLUE, 'Деления RS')} проходят мимо точек E и F.", niz=5)

s = xm + f.met('E', 'F', '4x', 'n') + f.met('F', 'S', 'x', 'n') + f.razmer('R', 'S', '6x', 9)
s += f.met('S', 'T', '4x', 'p') + f.met('E', 'H', '3x', 'p') + f.met('H', 'G', '4x', 'n', t=.625)
V['EF = 4x, EH = 3x, RE = x, сетка с шагом x.'] = f.risunok(
    s, f"{cv(GOLD, 'x')} = RS : 6; все точки стоят в узлах сетки.", fon=G, niz=6)

s = f.poly('REHU', BLUE, .45) + f.met('R', 'U', '4x', 'l', BLUE) + f.met('E', 'H', '3x', 'p', BLUE) + xm
V['с основаниями RU = 4x и EH = 3x и высотой RE = x.'] = f.risunok(s, f"а) площадь {cv(BLUE, 'REHU')}", fon=G)
s = f.poly('EFGH', GREEN, 0) + f.met('E', 'F', '4x', 'n', GREEN) + f.met('H', 'G', '4x', 'n', GREEN, t=.625)
s += f.met('E', 'H', '3x', 'p', GREEN) + f.met('F', 'G', '3x', 'l', GREEN) + xm
V['EFGH две стороны по 4x и две стороны по 3x.'] = f.risunok(s, f"б) периметр {cv(GREEN, 'EFGH')}", fon=G)
s = f.poly('UHGT', RED, .35) + f.met('U', 'T', '6x', 'v', RED) + f.met('H', 'G', '4x', 'n', RED, t=.625)
s += f.line((3, 3), (3, 4), RED, .8, True) + f.txt((3, 3.5), 'x', 3, 1.1, RED) + f.pryamoy((3, 3), (3, 4), (2, 3), RED) + xm
V['ST − EH = 4x − 3x = x'] = f.risunok(s, f"трапеция {cv(RED, 'UHGT')}", fon=G)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp_glava_07.vis.json'))
