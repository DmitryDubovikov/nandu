"""Рисунки главы 14: пол 300 × 300 см из четырёх светлых досок (60 см) и трёх тёмных (20 см). Координаты — в дециметрах, y вверх."""
import os
from ris import *
V = {}
PT = {'E': (0, 30), 'K': (30, 30), 'R': (30, 0), 'W': (0, 0)}
f = Ris(PT, ['EK', 'KR', 'RW', 'WE'], U=2.6, pole=12, mw=360)
XS = [0, 6, 8, 14, 16, 22, 24, 30]                    # края досок: светлая, тёмная, светлая, …
pol = lambda a, b: [(a, 30), (b, 30), (b, 0), (a, 0)]
kuski = list(zip(XS, XS[1:]))
sv, tm = kuski[::2], kuski[1::2]


def doski(s_col, s_op, kont, w):
    """Светлые доски залиты светлым, тёмные остаются цвета тёмного фона; у каждой доски виден контур."""
    return ''.join(f.poly(pol(*k), s_col, s_op, 0) for k in sv) + ''.join(f.line((x, 0), (x, 30), kont, w) for x in XS[1:-1])


fon = doski(INK, .16, DIM, .45)                       # чертёж условия тусклым
sh = lambda k, s, c: f.line((k[0], 30), (k[1], 30), c, 1.6) + f.txt(((k[0] + k[1]) / 2, 30), s, 0, -1.8, c)
zs = ''.join(f.zas((x, 30), col=INK, h=1.2, w=.5) for x in XS)
storona = f.razmer('W', 'R', '300 см', 7, BLUE)
xm = sh(sv[0], 'x', GOLD)

V['б) Чему равна ширина светлой доски?'] = f.uslovie(doski(INK, .6, INK, .55))
V['EK = 3 · 100 = 300 см'] = f.risunok(
    f.poly('EKRW', BLUE, .1, 1.3) + f.met('E', 'K', '3 м = 300 см', 'v', BLUE), f"{cv(BLUE, 'квадрат 3 м × 3 м')}, его площадь 9 м²", fon=fon)
V['x — ширина светлой доски.'] = f.risunok(xm, f"Неизвестная длина одна: {cv(GOLD, 'x')}.", fon=fon)
V['светлая часть — это весь пол EKRW без трёх тёмных досок.'] = f.risunok(
    ''.join(f.poly(pol(*k), GREEN, .35, .9) for k in sv) + xm, f"а) площадь {cv(GREEN, 'светлой части')}", fon=fon)
V['останутся четыре ширины светлой доски.'] = f.risunok(
    f.poly(pol(*sv[0]), VIO, .3, .9) + xm, f"б) ширина {cv(VIO, 'светлой доски')}", fon=fon)
V['сторона EK складывается из ширин четырёх светлых досок и трёх тёмных.'] = f.risunok(
    ''.join(sh(k, 'x', GOLD) for k in sv) + ''.join(sh(k, '20', RED) for k in tm) + zs + storona,
    f"четыре ширины {cv(GOLD, 'x')} и три ширины {cv(RED, '20')} вместе: {cv(BLUE, '300')}", niz=3, fon=fon)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp_glava_14.vis.json'))
