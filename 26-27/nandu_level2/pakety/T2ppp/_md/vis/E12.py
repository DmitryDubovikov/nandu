"""Рисунки главы 12: стрелка FHKNQTV на сетке 1 см, большая (клетка 3 см) и маленькая (стороны вдвое короче). Сантиметры, y вверх."""
import os
from ris import *
V = {}
PT = {'F': (0, 5), 'H': (4, 5), 'K': (4, 8), 'N': (8, 4), 'Q': (4, 0), 'T': (4, 3), 'V': (0, 3)}
SEG = ['FH', 'HK', 'KN', 'NQ', 'QT', 'TV', 'VF']
OFF = {'F': (-2.6, -1.6), 'H': (-2.6, -1.6), 'K': (-2.6, -1.4), 'N': (3.2, -1.4), 'Q': (-2.6, 4), 'T': (-2.6, 4.2), 'V': (-2.6, 4.2)}
f = Ris(PT, SEG, U=7, pole=11, mw=360, off=OFF)
fon = f.setka(-1, -1, 9, 9)
V['в) Чему равна площадь маленькой стрелки?'] = f.uslovie(f.setka(-1, -1, 9, 9, '#5b6a79', .35))

rez = f.poly(['F', 'H', 'T', 'V'], BLUE, .4) + f.poly('KNQ', GREEN, .4)
V['режем её по линии сетки KQ на прямоугольник FHTV и треугольник KNQ.'] = f.risunok(
    rez, f"а) площадь стрелки: {cv(BLUE, 'прямоугольник')} и {cv(GREEN, 'треугольник')}", fon=fon)


def para(U, shir, vys, dx, k, mw, metka, col, podpis):
    """Стрелка FHKNQTV слева и та же стрелка в k раз крупнее справа со сдвигом dx; в обеих выделена одна клетка."""
    g = Ris(PT, SEG, U=U, pole=12, mw=mw, off=OFF)
    g.x1, g.y1 = shir, vys
    t = lambda p: (dx + p[0] * k, p[1] * k)
    s = ''.join(g.line((i, 0), (i, 8), GRID, .25) + g.line((0, i), (8, i), GRID, .25) for i in range(9))
    s += ''.join(g.line(t((i, 0)), t((i, 8)), GRID, .25) + g.line(t((0, i)), t((8, i)), GRID, .25) for i in range(9))
    kl = [(0, 3), (1, 3), (1, 4), (0, 4)]
    a = g.poly(list(PT.values()), BLUE, .22, .8) + g.poly([t(p) for p in PT.values()], col, .22, .8)
    a += g.poly(kl, GOLD, .6, .7) + g.poly([t(p) for p in kl], GOLD, .6, .7)
    a += g.txt((0, 3.5), '1 см', -4.6, 1.1) + g.txt(t((0, 3.5)), metka, -3.6 - .9 * (len(metka) - 2), 1.1)
    return g.risunok(a, podpis, fon=s)


V['S(большой стрелки) = S(FHKNQTV) · 9'] = para(
    4, 38, 24, 14, 3, 620, '3 см', VIO, f"б) площадь {cv(VIO, 'большой стрелки')}: площадь {cv(GOLD, 'клетки')} стала больше в 9 раз")
V['S(маленькой стрелки) = S(FHKNQTV) : 4'] = para(
    7, 15, 8, 11, .5, 480, '0,5 см', RED, f"в) площадь {cv(RED, 'маленькой стрелки')}: площадь {cv(GOLD, 'клетки')} стала меньше в 4 раза")
m = (f.met('F', 'H', '4', 'v', BLUE) + f.txt((0, 4.5), '2', -2.4, 1.1, BLUE) + f.line('K', 'Q', GREEN, 1.3) + f.txt((4, 4.5), '8', -2.4, 1.1, GREEN) +
     f.line((4, 4), 'N', GREEN, .8, True) + f.txt((6, 4), '4', 0, -1.6, GREEN) + f.pryamoy((4, 4), 'N', 'K', GREEN))
V['S(FHKNQTV) = S(FHTV) + S(KNQ)'] = f.risunok(
    rez + m, f"{cv(BLUE, 'прямоугольник 4 × 2')} и {cv(GREEN, 'треугольник')} с основанием 8 и высотой 4", fon=fon)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp_glava_12.vis.json'))
