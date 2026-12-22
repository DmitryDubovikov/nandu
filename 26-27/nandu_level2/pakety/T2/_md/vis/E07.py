"""Рисунки главы 7. Координаты — в см, y вверх; x = BE = 8."""
import os
from ris import *
V = {}
PT = {'A': (5, 20), 'B': (0, 8), 'C': (24, 8), 'D': (15, 20), 'E': (0, 0), 'F': (24, 0)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'BE', 'EF', 'FC'], U=3.2, mw=380,
        off={'A': (-1.5, -2.4), 'D': (1.5, -2.4), 'B': (-3.4, 1.2), 'C': (3.4, 1.2), 'E': (-3, 3.2), 'F': (3, 3.2)})
V['б) Чему равна площадь BEFC?'] = f.uslovie()

xm = f.line('B', 'E', GOLD, 1.6) + f.met('B', 'E', 'x', 'l')            # исходное место x — BE
s = f.line('B', 'C', VIO) + f.line('E', 'F', VIO) + f.line('C', 'F', GOLD, 1.1) + xm
s += f.met('C', 'F', 'x', 'p') + f.met('B', 'C', '3x', 'n', VIO) + f.met('E', 'F', '3x', 'n', VIO)
V['BE = FC = x, BC = EF = 3x.'] = f.risunok(s, f"{cv(GOLD, 'x')} = BE; {cv(VIO, 'фиолетовые')} отрезки равны 3x")

s = ''.join(f.line(a, b, GREEN, 1.4) for a, b in ('BC', 'EF', 'CF', 'BE')) + f.met('B', 'E', 'x', 'l') + f.met('E', 'F', '3x', 'n', GREEN)
V['у прямоугольника BEFC две стороны по 3x и две стороны по x.'] = f.risunok(s + f.line('B', 'E', GOLD, 1.6), f"а) {cv(GREEN, 'периметр BEFC')}")

s = f.poly('BEFC', GREEN, .35) + xm + f.met('E', 'F', '3x', 'n', GREEN)
V['прямоугольник со сторонами 3x и x.'] = f.risunok(s, f"б) {cv(GREEN, 'площадь BEFC')}")

obsh = ''.join(f.line(a, b, LAB, 1.3) for a, b in ('AB', 'CD', 'DA'))
s = f.poly('ABCD', LAB, .1, 0) + f.poly('BEFC', BLUE, .15, 0) + obsh + f.line('B', 'C', RED, 1.2, True)
s += ''.join(f.line(a, b, BLUE, 1.4) for a, b in ('BE', 'EF', 'FC'))
s += f.met('B', 'E', '+', 'l', BLUE, 4) + f.met('F', 'C', '+', 'p', BLUE, 4) + f.met('E', 'F', '+', 'n', BLUE, 4) + f.met('B', 'C', '−', 'v', RED, 4)
V['минус отрезок BC, который кусок закрыл.'] = f.risunok(
    s, f"{cv(LAB, 'Общие')} отрезки исчезнут, {cv(BLUE, 'BE, EF, FC')} добавлены, {cv(RED, 'BC')} закрыт.")

s = f.line('B', 'C', RED, 1.2, True) + ''.join(f.line(a, b, BLUE, 1.4) for a, b in ('BE', 'EF', 'FC'))
s += f.met('B', 'E', 'x', 'l', BLUE) + f.met('F', 'C', 'x', 'p', BLUE) + f.met('E', 'F', '3x', 'n', BLUE) + f.met('B', 'C', '3x', 'v', RED)
V['78 − 62 = x + 3x + x − 3x'] = f.risunok(s, f"Разность периметров: {cv(BLUE, 'BE, EF и FC')} без {cv(RED, 'BC')}.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2_glava_07.vis.json'))
