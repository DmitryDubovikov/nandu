"""Рисунки главы 4. Координаты — в см, y вверх. x = AH = 15."""
import os
from ris import *
V = {}
PT = {'A': (0, 0), 'B': (30, 0), 'C': (30, 5), 'D': (18, 5), 'E': (18, 11), 'F': (8, 11), 'G': (8, 15), 'H': (0, 15), 'K': (0, 5)}
M = (30, 15)
f = Ris(PT, ['AB', 'BC', 'CD', 'DE', 'EF', 'FG', 'GH', 'HA', 'DK'], U=2.8, mw=400,
        off={'D': (2.6, -1.6), 'E': (2.8, -0.8), 'F': (2.6, -1.6), 'G': (0, -2.2)})
V['б) Чему равна длина отрезка FG?'] = f.uslovie(mw=400)
xm = f.line('A', 'H', GOLD, 1.6) + f.met('A', 'H', 'x', 'l', t=.6)       # исходное место x — отрезок AH

s = xm + f.met('A', 'B', '2x', 'n', BLUE) + f.line('A', 'B', BLUE) + f.line('B', 'C', GREEN) + f.met('B', 'C', '5', 'p', GREEN)
s += f.line('D', 'E', GREEN) + f.met('D', 'E', '6', 'p', GREEN)
V['AH = x, AB = 2x, BC = 5, DE = 6.'] = f.risunok(s, f"{cv(GOLD, 'x')} = AH; {cv(GREEN, 'зелёные')} длины даны")

s = f.poly('ABCK', BLUE, .3) + f.met('A', 'B', '2x', 'n', BLUE) + f.line('B', 'C', GREEN) + f.met('B', 'C', '5', 'p', GREEN) + xm
V['прямоугольник со сторонами AB = 2x и BC = 5.'] = f.risunok(s, f"а) периметр {cv(BLUE, 'ABCK')}")

s = f.line('B', 'C', GREEN) + f.met('B', 'C', '5', 'p', GREEN) + f.line('D', 'E', GREEN) + f.met('D', 'E', '6', 'p', GREEN)
s += f.line('F', 'G', RED, 1.5) + f.met('F', 'G', '?', 'l', RED)
V['FG — это сумма BC + DE + FG без BC и DE.'] = f.risunok(s, f"б) длина отрезка {cv(RED, 'FG')}")


# ——— рамка: копии сторон ступенек переезжают на стороны HM и BM, на старом месте остаётся пунктир ———
def edet(a, b, dx, dy, col, d):
    """Копия отрезка ab едет на (dx, dy) см; без анимации сразу лежит на новом месте."""
    to = f"translate({r2(dx * f.U)}px,{r2(-dy * f.U)}px)"
    return f.line(a, b, col, .7, True) + f"<g class='sl' style='--to:{to};--d:{d}s'>{f.line(a, b, col, 1.4)}</g>"


def imya(a, b, s, gde, col, d):
    m = f.met(a, b, s, 'v', col) if gde == 'v' else f.txt((a[0], (a[1] + b[1]) / 2), s, 5, 1.1, col)
    return f"<g class='fi' style='--d:{d}s'>{m}{f.zas(a, gde == 'p', LAB, 1.1, .5)}</g>"


s = f.line('C', M, MUT, .4, True) + f.line('G', M, MUT, .4, True) + f.txt(M, 'M', 3.2, -2.2, MUT, 3.4)
s += f"<circle cx='{f.xy(M)[0]}' cy='{f.xy(M)[1]}' r='0.75' fill='{MUT}'/>"
s += f.line('A', 'B', INK, 1.2) + f.line('A', 'H', INK, 1.2)
s += f.line('G', 'H', BLUE, 1.4) + f.met('H', 'G', 'GH', 'v', BLUE) + f.line('B', 'C', GREEN, 1.4) + f.txt((30, 2.5), 'BC', 5, 1.1, GREEN)
s += edet('F', 'E', 0, 4, BLUE, .4) + edet('D', 'C', 0, 10, BLUE, 1.9)
s += edet('D', 'E', 12, 0, GREEN, 3.4) + edet('F', 'G', 22, 0, GREEN, 4.9)
s += imya((8, 15), (18, 15), 'EF', 'v', BLUE, 1.6) + imya((18, 15), (30, 15), 'CD', 'v', BLUE, 3.1)
s += imya((30, 5), (30, 11), 'DE', 'p', GREEN, 4.6) + imya((30, 11), (30, 15), 'FG', 'p', GREEN, 6.1)
V['BC, DE и FG вместе займут всю сторону BM.'] = f.risunok(
    s, f"{cv(BLUE, 'EF и CD')} сдвинули вверх, {cv(GREEN, 'DE и FG')} сдвинули вправо.").replace("class='st'", "class='fx st'", 1)

s = f.poly(['A', 'B', M, 'H'], INK, .12, 1.3) + f.txt(M, 'M', 3.2, -2.2, MUT, 3.4) + xm
s += f.met('A', 'B', '2x', 'n', BLUE) + f.met('H', M, '2x', 'v', BLUE) + f.met('B', M, 'x', 'p', t=.6)
V['две стороны AB = 2x и две стороны AH = x.'] = f.risunok(s, f"периметр прямоугольника {cv(INK, 'ABMH')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2_glava_04.vis.json'))
