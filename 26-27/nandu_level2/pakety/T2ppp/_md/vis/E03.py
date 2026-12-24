"""Рисунки главы 3. Координаты — в кирпичах x, y вверх: квадрат LNZU 5 × 5, поворот на 90° переводит чертёж в себя."""
import os
from ris import *
V = {}
PT = {'L': (0, 0), 'N': (5, 0), 'Z': (5, 5), 'U': (0, 5)}
rot = lambda P: [(5 - y, x) for x, y in P]
UG = [[(0, 0), (2, 0), (2, 1), (1, 2), (0, 2)]]
BEL = [[(2, 0), (3, 0), (3, 1), (4, 2), (2, 2)]]
for _ in range(3):
    UG.append(rot(UG[-1]))
    BEL.append(rot(BEL[-1]))
kraya = lambda P: list(zip(P, P[1:] + P[:1]))
SEG = ['LN', 'NZ', 'ZU', 'UL'] + [e for P in UG + BEL for e in kraya(P)]
f = Ris(PT, SEG, U=13, mw=360)
xm = f.line((2, 2), (3, 2), GOLD, 1.6)
xn = xm + f.met((2, 2), (3, 2), 'x', 'v')
G = f.setka(0, 0, 5, 5, '#566677', .35)
kl = lambda i, j: [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]

V['б) Чему равна площадь одного закрашенного пятиугольника в квадрате LNZU?'] = f.uslovie(''.join(f.poly(P, MUT, .45, .1) for P in UG))
dl = f.line('L', (2, 0), INK, 1.4) + f.line('L', (0, 2), INK, 1.4) + f.met('L', (2, 0), '2x', 'n', INK) + f.met('L', (0, 2), '2x', 'l', INK)
kor = f.line((2, 0), (2, 1), GOLD, 1.4) + f.line((0, 2), (1, 2), GOLD, 1.4) + f.met((2, 0), (2, 1), 'x', 'p') + f.met((0, 2), (1, 2), 'x', 'v')
V['Стороны квадратика и короткие стороны x, длинные стороны 2x.'] = f.risunok(xn + dl + kor, f"{cv(GOLD, 'x')} — сторона квадратика")
s = xn + f.line('L', (2, 0), BLUE, 1.4) + f.line((3, 0), 'N', BLUE, 1.4) + f.line((2, 0), (3, 0), GOLD, 1.6)
s += f.met('L', (2, 0), '2x', 'n', BLUE) + f.met((2, 0), (3, 0), 'x', 'n') + f.met((3, 0), 'N', '2x', 'n', BLUE)
s += f.line((2, 0), (2, 2), GOLD, .6, True) + f.line((3, 0), (3, 2), GOLD, .6, True)
s += f.pryamoy((2, 0), (2, 1), (3, 0), GOLD)
V['стороны незакрашенного пятиугольника, которые идут вверх от LN, лежат на тех же прямых, что боковые стороны квадратика ⇒ сторона незакрашенного пятиугольника на LN равна x.'] = f.risunok(s, f"а) Между продолжениями сторон квадратика остаётся {cv(GOLD, 'отрезок длины x')}.")
srez = f.line((1, 2), (2, 2), INK, .6, True) + f.line((2, 2), (2, 1), INK, .6, True)
V['в углу L стоит квадрат 2x × 2x со срезанным уголком.'] = f.risunok(f.poly(UG[0], VIO, .4) + xn + dl + kor + srez, 'б) площадь закрашенного пятиугольника')
s = xn + f.met('L', (2, 0), '2x', 'n', INK) + f.met((2, 0), (3, 0), 'x', 'n') + f.met((3, 0), 'N', '2x', 'n', INK)
V['шаг сетки равен x, в квадрате LNZU 5 × 5 клеток.'] = f.risunok(f.chertezh(INK, .55) + s, f"сетка с шагом {cv(GOLD, 'x')}", fon=G)
s = ''.join(f.poly(P, BLUE, .45) for P in (kl(2, 0), kl(2, 1))) + f.poly([(3, 1), (4, 2), (3, 2)], GREEN, .45) + xn
V['На две целые клетки x × x и одну половину клетки.'] = f.risunok(s, f"незакрашенный пятиугольник: {cv(BLUE, 'две клетки')} и {cv(GREEN, 'половина клетки')}", fon=G)
s = ''.join(f.poly(P, BLUE, .45) for P in (kl(0, 0), kl(1, 0), kl(0, 1))) + f.poly([(1, 1), (2, 1), (1, 2)], GREEN, .45) + xn
V['режут закрашенный пятиугольник на три целые клетки и одну половину клетки.'] = f.risunok(s, f"закрашенный пятиугольник: {cv(BLUE, 'три клетки')} и {cv(GREEN, 'половина клетки')}", fon=G)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp_glava_03.vis.json'))
