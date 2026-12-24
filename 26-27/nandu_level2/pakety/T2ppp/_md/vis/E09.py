"""Рисунки главы 9. Координаты — в кирпичах x, y вверх. Пример 1: JSWU 6 × 3, UEQH 3 × 4. Пример 2: KPVZ 6 × 4, FNRT 4 × 2."""
import os
from ris import *
V = {}
# --- Пример 1
PT = {'J': (0, 0), 'S': (6, 0), 'W': (6, 3), 'U': (0, 3), 'E': (3, 3), 'Q': (3, 7), 'H': (0, 7)}
DET = [((0, 1), (3, 1)), ((0, 2), (3, 2)), ((3, 0), (3, 3)), ((4, 0), (4, 3)), ((5, 0), (5, 3))]
f = Ris(PT, ['JS', 'SW', 'WU', 'UJ', 'EQ', 'QH', 'HU', 'QS'] + DET, U=9, mw=330, off={'E': (3.2, -1.6), 'Q': (3.2, -1.2)})
xm = f.line((0, 0), (0, 1), GOLD, 1.6) + f.txt((0, .5), 'x', -3.2, 1.1)      # исходное место x — короткая сторона детали
V['б) Чему равна площадь четырёхугольника JSQH?'] = f.uslovie(mw=310)

s = f.met('U', 'E', '3x', 'n', BLUE) + f.line('U', 'E', BLUE)
s += f.line('J', 'S', BLUE) + f.met('J', 'S', '6x', 'n', BLUE) + f.line('S', 'W', BLUE) + f.met('S', 'W', '3x', 'p', BLUE)
s += f.line('E', 'Q', RED) + f.met('E', 'Q', '?', 'p', RED)
V['JS = 6x, SW = 3x, UE = 3x, а EQ — неизвестный отрезок.'] = f.risunok(
    s + xm, f"{cv(GOLD, 'x')} — короткая сторона детали, {cv(RED, 'EQ')} неизвестен")

s = f.poly('UEQH', GREEN, 0) + f.met('H', 'Q', '3x', 'v', GREEN) + f.met('E', 'Q', '?', 'p', RED)
V['две стороны UE = 3x и две стороны EQ.'] = f.risunok(s + xm, f"а) периметр {cv(GREEN, 'UEQH')}")
s = f.poly('JSQH', VIO, .35) + f.met('H', 'Q', '3x', 'v', VIO) + f.met('J', 'S', '6x', 'n', VIO)
V['высота JH состоит из отрезков JU = 3x и UH = EQ.'] = f.risunok(s + xm, f"б) площадь {cv(VIO, 'JSQH')}")

s = f.poly('JSWU', BLUE, .35) + f.poly('UEQH', GREEN, .35)
s += f.met('J', 'S', '6x', 'n', BLUE) + f.met('S', 'W', '3x', 'p', BLUE) + f.met('H', 'Q', '3x', 'v', GREEN) + f.met('E', 'Q', '?', 'p', RED)
V['у UEQH стороны UE = 3x и EQ, у JSWU стороны JS = 6x и SW = 3x.'] = f.risunok(
    s + xm, f"площадь {cv(GREEN, 'UEQH')} равна 2/3 площади {cv(BLUE, 'JSWU')}")

s = f.poly('JSWEQH', GOLD, 0) + f.met('J', 'S', '6x', 'n') + f.met('S', 'W', '3x', 'p') + f.met('E', 'Q', '4x', 'p')
s += f.met('H', 'Q', '3x', 'v') + f.met('E', 'W', '3x', 'v', t=.72) + f.met('J', 'H', '7x', 'l', t=.7)
V['такой же длины, как JH = 3x + 4x = 7x.'] = f.risunok(s, f"периметр фигуры {cv(GOLD, 'JSWEQH')}")

# --- Пример 2
PT = {'K': (0, 0), 'P': (6, 0), 'V': (6, 4), 'Z': (0, 4), 'F': (1, 1), 'N': (5, 1), 'R': (5, 3), 'T': (1, 3)}
DET = [((0, 1), (6, 1)), ((0, 3), (6, 3)), ((1, 1), (1, 3)), ((5, 1), (5, 3))]
DET += [((i, j), (i, j + 1)) for i in (2, 4) for j in (0, 3)]
g = Ris(PT, ['KP', 'PV', 'VZ', 'ZK'] + DET, U=11, mw=400,
        off={'F': (3, -1.8), 'N': (-3, -1.8), 'R': (-3, 4.4), 'T': (3, 4.4)})
ZAK = g.poly('FNRT', '#8fa3b8', .45, .3)
dt = lambda x0, y0, w, h, col=BLUE, op=.35: g.poly([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], col, op, .7)
V['б) Чему равна площадь KPVZ?'] = g.uslovie(ZAK, mw=380)

m = g.line((0, 0), (0, 1), GOLD, 1.6) + g.txt((0, .5), 'x', -3.2, 1.1) + g.line((0, 0), (2, 0), VIO, 1.6) + g.txt((1, 0), 'h', 0, 4.4, VIO)
xs = g.line((0, 1), (1, 1), GOLD) + g.met((0, 1), (1, 1), 'x', 'v') + g.line((5, 1), (6, 1), GOLD) + g.met((5, 1), (6, 1), 'x', 'v')
s = m + ''.join(g.line((i, 0), (i + 2, 0), VIO) + g.met((i, 0), (i + 2, 0), 'h', 'n', VIO) for i in (2, 4)) + g.zas((2, 0), col=VIO) + g.zas((4, 0), col=VIO)
s += xs + g.line('F', 'N', GREEN) + g.met('F', 'N', '3h − 2x', 'v', GREEN) + g.line('N', 'R', VIO) + g.met('N', 'R', 'h', 'l', VIO)
V['NR = h'] = g.risunok(s, f"{cv(GREEN, 'FN')} — это {cv(VIO, '3h')} без {cv(GOLD, '2x')}", fon=ZAK)

V['у детали две стороны x и две стороны h.'] = g.risunok(dt(0, 0, 2, 1, BLUE, 0) + m, f"а) периметр {cv(BLUE, 'детали')}", fon=ZAK)
# Справа от PV оставляем место под длину всей стороны.
g.pole = 16
s = g.poly('KPVZ', GREEN, .3) + g.met('Z', 'V', '3h', 'v', GREEN) + g.met('P', 'V', 'h + 2x', 'p', GREEN) + m
V['KPVZ — прямоугольник со сторонами KP = 3h и KZ = h + 2x.'] = g.risunok(s, f"б) площадь {cv(GREEN, 'KPVZ')}", mw=466, fon=ZAK)
g.pole = 9

d8 = [(0, 3, 2, 1), (2, 3, 2, 1), (4, 3, 2, 1), (0, 1, 1, 2), (5, 1, 1, 2), (0, 0, 2, 1), (2, 0, 2, 1), (4, 0, 2, 1)]
s = g.poly('FNRT', RED, .35) + ''.join(dt(*d) + g.txt((d[0] + d[2] / 2, d[1] + d[3] / 2), str(i), 0, 1.2, BLUE) for i, d in enumerate(d8, 1))
s += g.txt((3, 2), 'кусок', 0, 1.2, RED)
V['остаток — это восемь деталей.'] = g.risunok(s, f"{cv(BLUE, 'остаток')} — две площади {cv(RED, 'куска FNRT')}")

s = g.poly('FNRT', RED, .25) + g.met('F', 'N', '4x', 'v', RED) + g.met('N', 'R', '2x', 'l', RED)
s += g.line((0, 0), (0, 1), GOLD, 1.6) + g.txt((0, .5), 'x', -3.2, 1.1)
V['стороны FN = 3 · 2x − 2x = 4x и NR = 2x.'] = g.risunok(s, f"периметр {cv(RED, 'FNRT')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp_glava_09.vis.json'))
