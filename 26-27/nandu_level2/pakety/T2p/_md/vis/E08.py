"""Рисунки главы 8. Координаты — в кирпичах x; y вверх. Пример 1: x = AB : 6; пример 2: x = AB : 7."""
import os
from ris import *
V = {}


def skobka(r, a, b, s, col, x):
    """Вертикальная размерная скобка слева от чертежа: от уровня точки a до уровня b, на x единиц SVG левее крайней точки."""
    (xa, ya), (xb, yb) = r.xy(a), r.xy(b)
    l = lambda x1, y1, x2, y2, d='': f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{col}' stroke-width='0.5'{d}/>"
    p = " stroke-dasharray='0.8 1' stroke-opacity='0.6'"
    return (l(-x, ya, -x, yb) + l(-x - 1, ya, -x + 1, ya) + l(-x - 1, yb, -x + 1, yb) + (l(-x + 1, yb, xb, yb, p) if xb else '') +
            f"<text x='{-x - 3.6}' y='{r2((ya + yb) / 2 + 1.1)}' fill='{col}' font-size='3.2' text-anchor='middle' font-weight='600'>{s}</text>")


# ---------- пример 1: DCF зелёный, BCE синий, ABCF красный, AF фиолетовый
PT = {'A': (0, 0), 'B': (6, 0), 'C': (6, 3), 'D': (0, 3), 'E': (8, 0), 'F': (0, 7)}
f = Ris(PT, ['AE', 'BC', 'CD', 'AF', 'CE', 'CF'], U=8, mw=400, pole=14, off={'C': (3, -1.6), 'B': (0, 4.6)})
V['б) Чему равна площадь AECF?'] = f.uslovie(mw=380)
xm = f.line('A', (1, 0), GOLD, 1.6) + f.txt((0.5, 0), 'x', 0, 4.4)
s = xm + f.razmer('A', 'B', '6x', 9) + f.met('B', 'E', '2x', 'n') + f.met('A', 'D', '3x', 'l') + f.met('B', 'C', '3x', 'l', t=.6)
s += f.line('D', 'F', RED, 1.1, True) + f.met('D', 'F', '?', 'l', RED)
V['AB = 6x, BC = 3x, BE = 2x, а DF — неизвестный отрезок.'] = f.risunok(s, f"{cv(GOLD, 'x')} = AB : 6; длина {cv(RED, 'DF')} неизвестна.", niz=6)
s = f.line('A', 'D', VIO, 1.4) + f.line('D', 'F', VIO, 1.4, True) + xm + f.met('A', 'D', '3x', 'l', VIO) + f.met('D', 'F', '?', 'l', VIO)
V['отрезок AF состоит из отрезков AD = 3x и DF.'] = f.risunok(s, f"а) длина {cv(VIO, 'AF')}", niz=6)
s = f.poly('ABCF', RED, .3) + f.poly('BEC', BLUE, .45) + xm + f.txt((2.6, 1.3), '270 см²', col=RED)
s += f.met('B', 'E', '2x', 'n', BLUE) + f.met('B', 'C', '3x', 'l', BLUE, t=.7)
V['режет AECF на ABCF и треугольник BCE, а площадь ABCF дана.'] = f.risunok(s, f"б) площадь AECF: {cv(RED, 'ABCF')} и {cv(BLUE, 'BCE')}", niz=6)
s = f.poly('DCF', GREEN, .4) + f.poly('BEC', BLUE, .45) + xm + f.met('D', 'C', '6x', 'n', GREEN, t=.4) + f.met('D', 'F', '?', 'l', GREEN)
s += f.met('B', 'E', '2x', 'n', BLUE) + f.met('B', 'C', '3x', 'l', BLUE, t=.68) + f.pryamoy('D', 'C', 'F', GREEN) + f.pryamoy('B', 'E', 'C', BLUE)
V['у DCF катеты CD = 6x и DF, у BCE катеты BE = 2x и BC = 3x.'] = f.risunok(s, f"{cv(GREEN, 'DCF')} по площади как четыре {cv(BLUE, 'BCE')}", niz=2)
s = f.poly('ABCF', RED, .3) + xm + f.razmer('A', 'B', '6x', 9, RED) + f.met('B', 'C', '3x', 'l', RED, t=.68) + skobka(f, 'A', 'F', '7x', RED, 8)
V['с основаниями BC = 3x и AF = 3x + 4x = 7x и высотой AB = 6x.'] = f.risunok(s, f"трапеция {cv(RED, 'ABCF')}", niz=6)

# ---------- пример 2: CDE зелёный, ABCE синий, GBD красный, DG фиолетовый
PT = {'A': (0, 0), 'B': (7, 0), 'C': (7, 3), 'D': (1, 5), 'E': (0, 3), 'G': (1, 0), 'H': (1, 3)}
g = Ris(PT, ['AB', 'BC', 'CD', 'DE', 'EA', 'CE', 'DG', 'BD'], U=9, mw=430, pole=14, off={'H': (2.8, 4.2), 'D': (0, -2.4)})
V['б) Чему равна площадь ABCDE?'] = g.uslovie(mw=400)
xm = g.line('A', 'G', GOLD, 1.6) + g.txt((0.5, 0), 'x', 0, 4.4)
s = xm + g.met('G', 'B', '6x', 'n') + g.razmer('A', 'B', '7x', 9) + g.met('B', 'C', '3x', 'p') + g.met('A', 'E', '3x', 'l')
s += g.line('D', 'H', RED, 1.1, True) + g.met('D', 'H', '?', 'p', RED, t=.65)
V['AB = 7x, BC = 3x, AG = x, а DH — неизвестный отрезок.'] = g.risunok(s, f"{cv(GOLD, 'x')} = AG; длина {cv(RED, 'DH')} неизвестна.", niz=6)
s = xm + g.line('D', 'H', VIO, 1.4, True) + g.line('H', 'G', VIO, 1.4) + g.met('D', 'H', '?', 'p', VIO, t=.65)
s += g.met('H', 'G', '3x', 'p', VIO) + g.met('A', 'E', '3x', 'l', VIO)
V['AGHE — прямоугольник ⇒ GH = AE = 3x.'] = g.risunok(s, f"а) длина {cv(VIO, 'DG')}")
kus = g.poly('ABCE', BLUE, .3) + g.poly('CDE', GREEN, .45)
s = kus + xm + g.met('B', 'C', '3x', 'p', BLUE) + g.met('E', 'C', '7x', 'n', GREEN, t=.72) + g.line('D', 'H', GREEN, .9, True) + g.met('D', 'H', '?', 'p', GREEN, t=.65)
V['треугольника CDE с основанием CE = 7x и высотой DH.'] = g.risunok(s, f"б) площадь ABCDE: {cv(BLUE, 'ABCE')} и {cv(GREEN, 'CDE')}")
s = kus + xm + g.txt((1.8, 3.4), '1', col=GREEN, size=4.4) + g.txt((3.0, 0.7), '3 площади CDE', col=BLUE)
V['ABCE — это ABCDE без одного CDE, то есть 4 − 1 = 3 площади CDE.'] = g.risunok(s, f"кусок {cv(GREEN, 'CDE')} и остаток {cv(BLUE, 'ABCE')}")
s = g.poly('GBD', RED, .35) + xm + g.met('G', 'B', '6x', 'n', RED) + skobka(g, 'G', 'D', '5x', RED, 8) + g.pryamoy('G', 'B', 'D', RED)
V['у GBD катеты GB = 6x и DG = GH + DH = 3x + 2x = 5x.'] = g.risunok(s, f"треугольник {cv(RED, 'GBD')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p_glava_08.vis.json'))
