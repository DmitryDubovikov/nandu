"""Рисунки задачи T2ppp-70-1. Координаты — в кирпичах x, y вверх: прямоугольник 8 × 6, по краю 10 пятиугольников
и 4 маленьких квадрата в углах, внутри 7 больших квадратов, повёрнутых на 45°."""
import os
from ris import *
V = {}
otr_v = lambda P: [(x, 6 - y) for x, y in P]
otr_g = lambda P: [(8 - x, y) for x, y in P]
NIZ = [[(a, 0), (a + 2, 0), (a + 2, 1), (a + 1, 2), (a, 1)] for a in (1, 3, 5)]
LEV = [[(0, b), (0, b + 2), (1, b + 2), (2, b + 1), (1, b)] for b in (1, 3)]
PYAT = NIZ + [otr_v(P) for P in NIZ] + LEV + [otr_g(P) for P in LEV]
romb = lambda p: [(p[0], p[1] - 1), (p[0] + 1, p[1]), (p[0], p[1] + 1), (p[0] - 1, p[1])]
ZBOL = [romb(p) for p in ((3, 4), (5, 4), (3, 2), (5, 2))]
BBOL = [romb(p) for p in ((2, 3), (4, 3), (6, 3))]
MAL = [[(a, b), (a + 1, b), (a + 1, b + 1), (a, b + 1)] for a in (0, 7) for b in (0, 5)]
PT = {'G': (0, 6), 'K': (8, 6), 'V': (8, 0), 'Z': (0, 0), 'D': (1, 6), 'E': (3, 6), 'R': (8, 3), 'N': (3, 0), 'L': (0, 1)}
kraya = lambda P: list(zip(P, P[1:] + P[:1]))
SEG, bylo = [], set()
for P in PYAT + ZBOL + BBOL + MAL:
    for e in kraya(P):
        if frozenset(e) not in bylo:
            bylo.add(frozenset(e)); SEG.append(e)
f = Ris(PT, SEG, U=12, mw=440)
CH = ['DR', 'RN', 'NL', 'LD']
chet = lambda c, w: ''.join(f.line(a, b, c, w) for a, b in CH)
SHTR = ''.join(f.line(a, b, '#3d6c9c', .5) for a, b in CH)          # четырёхугольник тусклым на рисунках решения
xm = f.line('G', 'D', GOLD, 1.6) + f.met('G', 'D', 'x', 'v')
G = f.setka(0, 0, 8, 6, '#566677', .35)
zakr = lambda c1, c2, o1=.45, o2=.45, w=.5: ''.join(f.poly(P, c1, o1, w) for P in PYAT) + ''.join(f.poly(P, c2, o2, w) for P in ZBOL)
ris = lambda s, p, fon='', **kw: f.risunok(s, p, fon=fon + SHTR, **kw)

V['г) Чему равна площадь DRNL?'] = figure(f.svg(zakr(MUT, MUT, w=.1) + f.chertezh(INK, .55) + chet(BLUE, 1.1) + f.bukvy(LAB), 'Рисунок условия'))

s = xm + f.line('D', 'E', GOLD, 1.1) + f.zas('D') + f.zas('E') + f.met('D', 'E', '2x', 'v')
s += f.razmer('Z', 'V', '8x', 8, INK) + f.txt('G', '6x', -4.2, 36 + 1.1, INK)
V['GD = x, DE = 2x, GK = 8x, GZ = 6x.'] = ris(s, f"{cv(GOLD, 'x')} = GD, сторона маленького квадрата", niz=6)

# У вершины крыши среднего домика сходятся три квадрата.
s = f.poly(PYAT[4], BLUE, .45) + ''.join(f.poly(q, GREEN, .23, .65) for q in (ZBOL[0], ZBOL[1], BBOL[1]))
s += ''.join(f.line((i, 6), (i, 5), GOLD, 1.2) + f.met((i, 5), (i, 6), 'x', 'p' if i==5 else 'l') for i in (1, 3, 5, 7))
s += f.line((3, 5), (5, 5), INK, .6, True) + f.met((3, 5), (5, 5), '2x', 'v', INK, t=.265)
# Квадрат, достроенный на скатах, и обе диагонали.
s += f.line((3, 5), (4, 6), INK, .55, True) + f.line((4, 6), (5, 5), INK, .55, True)
s += f.line((4, 5), (4, 6), GOLD, .75, True)
s += f.line((4, 5), (4, 4), GOLD, .75, True) + f.txt((4, 4.6), 'x', 2.4, .8)
s += f.pryamoy((4, 4), (3, 5), (5, 5), INK, 2.4)
V['от середины основания крыши до её вершины ровно x.'] = f.risunok(
    s, f"Скаты {cv(BLUE, 'среднего домика')} — стороны {cv(GREEN, 'больших квадратов')}. Половина {cv(GOLD, 'вертикальной диагонали')} равна x.")
# пятиугольник на стороне GK, основание DE
P = PYAT[3]
KL = [[(a, 5), (a + 1, 5), (a + 1, 6), (a, 6)] for a in (1, 2)]
PO = [[(1, 5), (2, 5), (2, 4)], [(3, 5), (2, 5), (2, 4)]]
s = ''.join(f.poly(q, BLUE, .5) for q in KL) + ''.join(f.poly(q, GREEN, .5) for q in PO) + xm
V['На две целые клетки x × x и две половины клетки.'] = f.risunok(
    s, f"а) площадь пятиугольника: {cv(BLUE, 'две клетки')} и {cv(GREEN, 'две половины')}", fon=G)

B = ''.join(f.poly(q, GREEN, .45) for q in BBOL + MAL)
V['это весь GKVZ минус закрашенная часть; площадь закрашенной части дана.'] = ris(f.poly('GKVZ', MUT, .0, .8) + zakr(MUT, MUT, .3, .3, .2) + B + xm,
                                           f"б) площадь {cv(GREEN, 'незакрашенной части')}")
s = ''.join(f.line(a, b, BLUE, 1.5) for a, b in ('GK', 'KV', 'VZ', 'ZG')) + xm
s += f.razmer('Z', 'V', '8x', 8, BLUE) + f.txt('G', '6x', -4.2, 36 + 1.1, BLUE)
V['в периметре GKVZ две стороны по 8x и две стороны по 6x.'] = ris(s, f"в) {cv(BLUE, 'периметр GKVZ')}", niz=6)

KUS = [('GDL', RED), ('KRD', GOLD), ('VNR', GREEN), ('ZLN', VIO)]
s = f.poly('DRNL', BLUE, .4, 1.2) + ''.join(f.poly(t, c, .18, .7) for t, c in KUS)
V['прямоугольные треугольники GDL, KRD, VNR и ZLN.'] = f.risunok(
    s, f"г) площадь {cv(BLUE, 'DRNL')}: из GKVZ вычитаем {cv(RED, 'GDL')}, {cv(GOLD, 'KRD')}, {cv(GREEN, 'VNR')}, {cv(VIO, 'ZLN')}")

s = zakr(BLUE, GREEN) + f.line((4, 6), (4, 0), INK, .7, True) + f.line((0, 3), (8, 3), INK, .7, True)
for n, p in (('1', (2, 5.3)), ('2', (1.2, 4)), ('3', (3, 4)), ('4', (4, 5.3)), ('5', (4, 1.25))):
    dx = 3.2 if n in '45' else 0
    s += f.txt(p, n, dx, 1.3, '#ffffff', 4)
V['Разделим GKVZ пунктиром на четверти и пронумеруем несколько закрашенных деталей.'] = f.risunok(
    s, f"{cv(BLUE, '10 пятиугольников')} и {cv(GREEN, '4 больших квадрата')}; пунктир — границы четвертей")

R = ZBOL[0]
s = ''.join(f.poly([(3, 4), R[i], R[(i + 1) % 4]], GREEN, .5) for i in range(4)) + xm
V['Линии сетки режут его на четыре половины клетки.'] = f.risunok(s, f"{cv(GREEN, 'большой квадрат')} — четыре половины клетки", fon=G)

s = ''.join(f.poly(t, c, .25, 1) for t, c in KUS)
s += f.met('G', 'D', 'x', 'v', RED) + f.met('G', 'L', '5x', 'l', RED) + f.met('L', 'Z', 'x', 'l', VIO) + f.met('Z', 'N', '3x', 'n', VIO)
s += f.met('N', 'V', '5x', 'n', GREEN) + f.met('V', 'R', '3x', 'p', GREEN) + f.met('R', 'K', '3x', 'p', GOLD) + f.txt((5, 6), '7x', 0, -1.8, GOLD)
V['катеты считаем по клеткам сетки.'] = f.risunok(s, 'Катеты четырёх лишних треугольников', fon=G)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp-70-1.vis.json'))
