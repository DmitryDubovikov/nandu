"""Рисунки главы 11: картина 24 × 12, белая полоса w = 3, рама x = 5. Координаты — в сантиметрах, y вверх."""
import os
from ris import *
V = {}
PT = {'P': (0, 28), 'S': (40, 28), 'V': (40, 0), 'Z': (0, 0),
      'E': (5, 23), 'F': (35, 23), 'K': (35, 5), 'T': (5, 5),
      'G': (8, 20), 'J': (32, 20), 'L': (32, 8), 'N': (8, 8)}
SEG = ['PS', 'SV', 'VZ', 'ZP', 'EF', 'FK', 'KT', 'TE', 'GJ', 'JL', 'LN', 'NG']
UGOL = {'E': (-2.6, -1.4), 'F': (2.6, -1.4), 'K': (2.8, 4), 'T': (-2.6, 4),
        'G': (2.8, 4.2), 'J': (-2.8, 4.2), 'L': (-2.8, -1.8), 'N': (2.8, -1.8)}   # буквы картины — внутри картины
f = Ris(PT, SEG, U=3.2, pole=13, mw=480, off=UGOL)


def ramka(vn, nt, col, op=.3):
    """Полоса между прямоугольниками vn (внешний) и nt (внутренний)."""
    d = lambda q: 'M' + ' L'.join('%s,%s' % f.xy(n) for n in q) + ' Z'
    return f"<path d='{d(vn)} {d(nt)}' fill='{col}' fill-opacity='{op}' fill-rule='evenodd' stroke='none'/>"


def gor(y, xs, ss, cols, dy=-1.8):
    """Горизонталь на высоте y, разбитая точками xs: подписи ss, цвета cols."""
    s = ''
    for a, b, t, c in zip(xs, xs[1:], ss, cols):
        s += f.line((a, y), (b, y), c, 1.5) + f.txt(((a + b) / 2, y), t, 0, dy, c)
    return s + ''.join(f.zas((x, y), col=INK, h=1.3, w=.6) for x in xs)


def ver(x, ys, ss, cols, dx=3.4):
    """Вертикаль на x, разбитая точками ys (сверху вниз)."""
    s = ''
    for a, b, t, c in zip(ys, ys[1:], ss, cols):
        s += f.line((x, a), (x, b), c, 1.5) + f.txt((x, (a + b) / 2), t, dx, 1.1, c)
    return s + ''.join(f.zas((x, y), vert=True, col=INK, h=1.3, w=.6) for y in ys)


pt = lambda a, b: f.line(a, b, MUT, .4, True)
bel, rama = ramka('EFKT', 'GJLN', BLUE), ramka('PSVZ', 'EFKT', GOLD, .25)
kart = f.poly('GJLN', GREEN, .18, .8)
wm = f.line((5, 14), (8, 14), BLUE, 1.6) + f.txt((6.5, 14), 'w', 0, -1.8, BLUE)
xm = f.line((0, 14), (5, 14), GOLD, 1.6) + f.txt((2.5, 14), 'x', 0, -1.8)
EFr = lambda s: gor(23, (5, 8, 32, 35), s, (BLUE, GREEN, BLUE)) + pt((8, 20), (8, 23)) + pt((32, 20), (32, 23))
FKr = lambda s, dx=3.4: ver(35, (23, 20, 8, 5), s, (BLUE, GREEN, BLUE), dx) + pt((32, 20), (35, 20)) + pt((32, 8), (35, 8))
PSr = lambda s: gor(28, (0, 5, 35, 40), s, (GOLD, VIO, GOLD)) + pt((5, 23), (5, 28)) + pt((35, 23), (35, 28))
SVr = lambda s, dx=3.4: ver(40, (28, 23, 5, 0), s, (GOLD, VIO, GOLD), dx) + pt((35, 23), (40, 23)) + pt((35, 5), (40, 5))

V['в) Чему равна длина PS?'] = f.uslovie(ramka('PSVZ', 'EFKT', MUT, .4) + ramka('EFKT', 'GJLN', INK, .6))
V['w — ширина белой полосы, x — ширина рамы.'] = f.risunok(
    bel + rama + wm + xm, f"{cv(BLUE, 'w')} — ширина белой полосы, {cv(GOLD, 'x')} — ширина рамы")
V['EF = w + GJ + w'] = f.risunok(
    bel + kart + EFr(('w', 'GJ', 'w')), f"EF складывается из {cv(GREEN, 'GJ')} и двух ширин {cv(BLUE, 'w')}")
V['SV = x + FK + x'] = f.risunok(
    rama + PSr(('x', 'EF', 'x')) + SVr(('x', 'FK', 'x'), 4), f"К сторонам {cv(VIO, 'EFKT')} рама добавляет по две ширины {cv(GOLD, 'x')}")
V['ширина белой полосы — это w, половина разности EF и GJ.'] = f.risunok(bel + wm, f"а) ширина {cv(BLUE, 'белой полосы')}")
V['ширина рамы — это x.'] = f.risunok(rama + xm, f"б) ширина {cv(GOLD, 'рамы')}")
V['PS складывается из EF и двух ширин рамы x.'] = f.risunok(
    rama + PSr(('x', 'EF', 'x')), f"в) длина PS: {cv(VIO, 'EF')} и две ширины {cv(GOLD, 'x')}")
V['EF длиннее GJ на две ширины белой полосы, по одной с каждого края.'] = f.risunok(
    bel + kart + EFr(('w', '24', 'w')), f"Два синих куска вместе: {cv(BLUE, 'w + w = 6')}")
V['FK = 3 + 12 + 3 = 18'] = f.risunok(
    bel + kart + EFr(('3', '24', '3')) + FKr(('3', '12', '3')), f"Стороны EFKT: {cv(VIO, '30')} и {cv(VIO, '18')}")
V['SV = x + 18 + x = 18 + 2x'] = f.risunok(
    rama + PSr(('x', '30', 'x')) + SVr(('x', '18', 'x'), 4), 'периметр PSVZ равен 136 см')
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp_glava_11.vis.json'))
