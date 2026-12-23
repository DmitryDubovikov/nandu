"""Рисунки главы 8. Координаты — в кирпичах x, y вверх: прямоугольник ABCD 8 × 3, квадрат EFGH 4 × 4 справа, K и T достроены."""
import os
from ris import *
V = {}
PINK, TEAL = '#f58ac0', '#4fd1c5'


def razmer_v(f, a, b, s, dx=8, col=GOLD):
    """Размерная скобка вертикального отрезка, вынесенная вправо (dx > 0) или влево (dx < 0)."""
    (x, y1), (_, y2) = f.xy(a), f.xy(b)
    X = r2(x + dx)
    t = lambda y: f"<line x1='{X - 1}' y1='{y}' x2='{X + 1}' y2='{y}' stroke='{col}' stroke-width='0.5'/>"
    return (f"<line x1='{X}' y1='{y1}' x2='{X}' y2='{y2}' stroke='{col}' stroke-width='0.5'/>" + t(y1) + t(y2) +
            f"<text x='{r2(X + (4 if dx > 0 else -4))}' y='{r2((y1 + y2) / 2 + 1.1)}' fill='{col}' font-size='3.2' text-anchor='middle' font-weight='600'>{s}</text>")


PT = {'A': (0, 0), 'B': (8, 0), 'C': (8, 3), 'D': (0, 3), 'E': (8, 1), 'F': (12, 1), 'G': (12, 5), 'H': (8, 5), 'P': (0, 2), 'Q': (6, 0)}
SEG = ['AB', 'BH', 'CD', 'DA', 'EF', 'FG', 'GH', 'PQ', 'QC', 'PC', 'QG', 'PG']
off = {'D': (-3.2, 0), 'P': (-3.2, 1.4), 'Q': (0, 4.4), 'B': (1.5, 4.4), 'C': (3, 3.8), 'E': (2.8, 4.2), 'F': (3.4, 1.4), 'H': (0, -2.2), 'G': (2, -2.2)}
KW = dict(U=8, mw=520, pole=13)
f = Ris(PT, SEG, off=off, **KW)
g = Ris(dict(PT, K=(12, 0), T=(0, 5)), SEG, off=dict(off, K=(2, 4.4), T=(-2, -2.2)), **KW)      # с достроенными K и T
V['б) Чему равна площадь PQG?'] = f.uslovie(mw=480)
G = f.setka(0, 0, 8, 3) + f.setka(8, 1, 12, 5)
GB = g.setka(0, 0, 12, 5)
xk = lambda r: r.line('B', 'E', GOLD, 1.6) + r.txt((8, .5), 'x', -2.4, 1.1)      # исходное место x — отрезок BE

s = xk(f) + f.met('A', 'Q', '6x', 'n') + f.met('Q', 'B', '2x', 'n') + f.met('A', 'P', '2x', 'l') + f.met('P', 'D', 'x', 'l')
s += f.txt((8, 1.95), '2x', -2.3, 1, size=2.9).replace('<text', "<text paint-order='stroke' stroke='#131a23' stroke-width='0.9'") + f.met('C', 'H', '2x', 'l', t=.72) + f.met('F', 'G', '4x', 'p') + f.met('H', 'G', '4x', 'v')
V['AB = 8x, BC = 3x, EF = 4x, сетка с шагом x.'] = f.risunok(s, f"{cv(GOLD, 'x')} = BE; все точки стоят в узлах сетки.", fon=G)

KA = [('APQ', VIO), ('QBC', GREEN), ('PDC', RED)]
s = ''.join(f.poly(p, c, .35, .7) for p, c in KA) + f.poly('PQC', BLUE, .45) + xk(f)
V['лишних кусков три: прямоугольные треугольники APQ, QBC и PDC.'] = f.risunok(s,
    f"а) {cv(BLUE, 'PQC')} — это ABCD без {cv(VIO, 'APQ')}, {cv(GREEN, 'QBC')}, {cv(RED, 'PDC')}.", fon=G)

s = g.poly('PQG', BLUE, .4) + xk(g)
s += ''.join(g.line(a, b, MUT, .9, dash=True) for a, b in ('BK', 'FK', 'DT', 'HT'))
V['стороны квадрата параллельны сторонам ABCD ⇒ AKGT — прямоугольник.'] = g.risunok(s,
    f"Пунктир — продолжения AB, GF, AD и GH; они встречаются в точках {cv(MUT, 'K')} и {cv(MUT, 'T')}.", fon=GB)

KB = [('APQ', VIO), ('QKG', PINK), ('PTG', TEAL)]
s = ''.join(g.poly(p, c, .3, .7) for p, c in KB) + g.poly('PQG', BLUE, .45) + xk(g)
V['лишних кусков снова три: прямоугольные треугольники APQ, QKG и PTG.'] = g.risunok(s,
    f"б) {cv(BLUE, 'PQG')} — это AKGT без {cv(VIO, 'APQ')}, {cv(PINK, 'QKG')}, {cv(TEAL, 'PTG')}.", fon=GB)

s = ''.join(f.poly(p, c, .35, .7) for p, c in KA) + f.poly('PQC', BLUE, .12) + xk(f)
s += f.met('A', 'P', '2x', 'l', VIO) + f.razmer('A', 'Q', '6x', 7, VIO) + f.razmer('Q', 'B', '2x', 7, GREEN) + razmer_v(f, 'B', 'C', '3x', 7, GREEN)
s += f.met('P', 'D', 'x', 'l', RED) + f.met('D', 'C', '8x', 'v', RED, t=.4)
V['1. Найдём S(ABCD), S(APQ), S(QBC) и S(PDC).'] = f.risunok(s,
    f"Катеты кусков {cv(VIO, 'APQ')}, {cv(GREEN, 'QBC')}, {cv(RED, 'PDC')}.", fon=G)

s = ''.join(g.poly(p, c, .3, .7) for p, c in KB) + g.poly('PQG', BLUE, .12) + xk(g)
s += razmer_v(g, 'P', 'T', '3x', -7, TEAL) + g.razmer('T', 'G', '12x', -6, TEAL) + g.razmer('Q', 'K', '6x', 7, PINK) + razmer_v(g, 'K', 'G', '5x', 7, PINK)
s += g.met('A', 'P', '2x', 'l', VIO) + g.razmer('A', 'Q', '6x', 7, VIO)
V['TG = AK = 12x'] = g.risunok(s, f"Катеты кусков {cv(VIO, 'APQ')}, {cv(PINK, 'QKG')}, {cv(TEAL, 'PTG')}.", fon=GB)

s = f.poly('EFGH', INK, .22) + xk(f) + f.met('F', 'G', '4x', 'p', INK) + f.met('H', 'G', '4x', 'v', INK)
V['у квадрата EFGH четыре стороны по 4x.'] = f.risunok(s, f"периметр {cv(INK, 'EFGH')}", fon=G)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp_glava_08.vis.json'))
