"""Рисунки главы 1. Координаты — в кирпичах x, y вверх.
Пример 1: KNTZ 12 × 7, снизу 4 стоячие детали 3 × 4, сверху 3 лежачие 4 × 3. Пример 2: квадрат BFQV 15 × 15,
снизу 3 лежачие 5 × 3, сверху 5 стоячих 3 × 5, между ними закрашенный DGHL 15 × 7."""
import os
from ris import *
V = {}


def razmer_v(f, a, b, s, dx=8, col=GOLD):
    """Размерная скобка вертикального отрезка, вынесенная вправо (dx > 0) или влево (dx < 0)."""
    (x, y1), (_, y2) = f.xy(a), f.xy(b)
    X = r2(x + dx)
    t = lambda y: f"<line x1='{X - 1}' y1='{y}' x2='{X + 1}' y2='{y}' stroke='{col}' stroke-width='0.5'/>"
    return (f"<line x1='{X}' y1='{y1}' x2='{X}' y2='{y2}' stroke='{col}' stroke-width='0.5'/>" + t(y1) + t(y2) +
            f"<text x='{r2(X + (4 if dx > 0 else -4))}' y='{r2((y1 + y2) / 2 + 1.1)}' fill='{col}' font-size='3.2' text-anchor='middle' font-weight='600'>{s}</text>")


def shire(r, *args, **kw):
    """Рисунок с полями под боковые скобки: масштаб чертежа на экране прежний."""
    w = r.U * (r.x1 - r.x0)
    r.pole = 16
    out = r.risunok(*args, mw=round(r.mw * (w + 32) / (w + 18)), **kw)
    r.pole = 9
    return out


pr = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

# ——— пример 1 ———
PT = {'K': (0, 0), 'N': (12, 0), 'T': (12, 7), 'Z': (0, 7), 'E': (0, 4), 'J': (12, 4), 'M': (4, 7)}
SEG = ['KN', 'NT', 'TZ', 'ZK', 'EJ', 'EM', ((8, 4), (8, 7)), ((4, 4), (4, 7))] + [((i, 0), (i, 4)) for i in (3, 6, 9)]
f = Ris(PT, SEG, U=6, mw=420)
NIZ, VERH = [pr(i, 0, i + 3, 4) for i in (0, 3, 6, 9)], [pr(i, 4, i + 4, 7) for i in (0, 4, 8)]
V['б) Чему равна площадь EJTM?'] = f.uslovie(mw=400)
s = ''.join(f.poly(d, BLUE, .18, .7) for d in NIZ) + ''.join(f.poly(d, GREEN, .18, .7) for d in VERH)
s += f.line('E', 'J', INK, 1.3) + ''.join(f.zas((i, 4), col=INK) for i in (0, 12))
s += ''.join(f.txt((i + 1.5, 4), 'кор.', 0, 4.4, BLUE, 2.8) for i in (0, 3, 6, 9))
s += ''.join(f.txt((i + (2.6 if i == 0 else 2), 4), 'длин.', 0, -1.8, GREEN, 2.8) for i in (0, 4, 8))
V['Снизу к EJ примыкают четыре короткие стороны деталей, сверху три длинные.'] = f.risunok(
    s, f"Вдоль EJ: {cv(BLUE, '4 короткие')} = {cv(GREEN, '3 длинные')}.")
xm = f.line((0, 0), (1, 0), GOLD, 1.6) + f.txt((.5, 0), 'x', 0, 4.4)      # исходное место x — треть короткой стороны на KN
s = xm + ''.join(f.zas((i, 0), h=1) for i in (1, 2, 3)) + f.met((3, 0), (6, 0), '3x', 'n') + f.met((6, 0), (9, 0), '3x', 'n') + f.met((9, 0), (12, 0), '3x', 'n')
s += f.line('E', 'J', GOLD, 1) + f.txt((7.5, 4), '12x', 0, 4.4)
# По одному делению на кирпич. Над EJ видны группы по четыре, под ним по три.
s += ''.join(f.zas((i, 4), h=1.2, w=.55) for i in range(1, 12))
s += f.met('K', 'E', '4x', 'l') + f.met('E', 'Z', '3x', 'l') + f.met('Z', 'M', '4x', 'v') + f.met('M', 'T', '8x', 'v') + razmer_v(f, 'N', 'T', '7x', 8)
V['EJ = 12x, KE = 4x, EZ = 3x, MT = 8x.'] = shire(f, s, f"Каждое деление на EJ равно {cv(GOLD, 'x')}. Снизу на одну деталь приходится 3 деления, сверху 4.")
D = pr(6, 0, 9, 4)
s = f.poly(D, BLUE, .3) + f.met((6, 0), (9, 0), '3x', 'n', BLUE) + f.met((6, 4), (9, 4), '3x', 'v', BLUE)
s += f.met((6, 0), (6, 4), '4x', 'l', BLUE) + f.met((9, 0), (9, 4), '4x', 'p', BLUE) + xm
V['у детали две стороны по 3x и две стороны по 4x.'] = f.risunok(s, f"а) периметр {cv(BLUE, 'детали')}")
s = f.poly('EJTM', GREEN, .4) + f.met('E', 'J', '12x', 'n', GREEN, t=.625) + f.met('M', 'T', '8x', 'v', GREEN)
s += f.line('E', 'Z', GREEN, 1) + f.met('E', 'Z', '3x', 'l', GREEN) + f.pryamoy('E', 'Z', 'J', GREEN) + xm
V['трапеция с основаниями EJ = 12x и MT = 8x и высотой EZ = 3x.'] = f.risunok(s, f"б) площадь {cv(GREEN, 'EJTM')}")
s = f.poly('KNTZ', RED, 0) + f.met('K', 'N', '12x', 'n', RED) + f.met('Z', 'T', '12x', 'v', RED)
s += razmer_v(f, 'K', 'Z', '7x', -8, RED) + razmer_v(f, 'N', 'T', '7x', 8, RED) + xm
V['KNTZ две стороны по 12x и две стороны по 7x.'] = shire(f, s, f"периметр {cv(RED, 'KNTZ')}")

# ——— пример 2 ———
PT = {'B': (0, 0), 'F': (15, 0), 'Q': (15, 15), 'V': (0, 15), 'D': (0, 3), 'G': (15, 3), 'H': (15, 10), 'L': (0, 10)}
SEG = ['BF', 'FQ', 'QV', 'VB', 'DG', 'LH'] + [((i, 0), (i, 3)) for i in (5, 10)] + [((i, 10), (i, 15)) for i in (3, 6, 9, 12)]
g = Ris(PT, SEG, U=5, mw=400)
Z = lambda op=.28: g.poly('DGHL', MUT, op, 0)
NIZ, VERH = [pr(i, 0, i + 5, 3) for i in (0, 5, 10)], [pr(i, 10, i + 3, 15) for i in (0, 3, 6, 9, 12)]
V['б) Чему равен периметр BFQV?'] = g.uslovie(Z(.45), mw=380)
s = Z() + ''.join(g.poly(d, GREEN, .18, .7) for d in NIZ) + ''.join(g.poly(d, BLUE, .18, .7) for d in VERH)
s += ''.join(g.txt((i + 2.5, 0), 'длин.', 0, 4.4, GREEN, 2.8) for i in (0, 5, 10))
s += ''.join(g.txt((i + 1.5, 15), 'кор.', 0, -1.8, BLUE, 2.8) for i in (0, 3, 6, 9, 12))
s += g.line('B', 'F', GREEN, 1.4) + g.line('V', 'Q', BLUE, 1.4)
V['Вдоль BF лежат три длинные стороны деталей, вдоль VQ пять коротких.'] = g.risunok(
    s, f"BF = VQ: {cv(GREEN, '3 длинные')} = {cv(BLUE, '5 коротких')}.")
xg = g.line((0, 15), (1, 15), GOLD, 1.6) + g.txt((.6, 15), 'x', 0, -1.8)      # исходное место x — треть короткой стороны на VQ
xg += ''.join(g.zas((i, 15), h=1) for i in (1, 2, 3))
s = Z() + g.line('B', 'V', VIO, 1.4) + ''.join(g.zas(p, True, VIO, h=.9) for p in 'BDLV')
s += g.met('B', 'D', '3x', 'l', VIO) + g.met('D', 'L', '7x', 'l', RED) + g.met('L', 'V', '5x', 'l', VIO)
s += g.line('D', 'L', RED, 1.4) + g.line('B', 'F', GREEN, 1.4) + g.met('B', 'F', '15x', 'n', GREEN) + xg
V['DL = 15x − 8x = 7x'] = g.risunok(s, f"BV = BF: {cv(VIO, '3x')} + {cv(RED, 'DL')} + {cv(VIO, '5x')} = {cv(GREEN, '15x')}.")
D = pr(6, 10, 9, 15)
s = Z() + g.poly(D, BLUE, .4) + g.met((6, 10), (9, 10), '3x', 'n', BLUE) + g.met((6, 10), (6, 15), '5x', 'p', BLUE) + xg
V['прямоугольник со сторонами 3x и 5x.'] = g.risunok(s, f"а) площадь {cv(BLUE, 'детали')}")
s = Z() + g.poly('BFQV', GREEN, 0) + g.met('B', 'F', '15x', 'n', GREEN) + g.met('V', 'Q', '15x', 'v', GREEN)
s += razmer_v(g, 'B', 'V', '15x', -8, GREEN) + razmer_v(g, 'F', 'Q', '15x', 8, GREEN) + xg
V['у квадрата BFQV четыре стороны по 15x.'] = shire(g, s, f"б) периметр {cv(GREEN, 'BFQV')}")
s = g.poly('DGHL', RED, .3) + g.met('D', 'G', '15x', 'v', RED) + g.met('L', 'H', '15x', 'n', RED)
s += g.met('D', 'L', '7x', 'l', RED) + g.met('G', 'H', '7x', 'p', RED) + xg
V['DGHL две стороны по 15x и две стороны по 7x.'] = g.risunok(s, f"периметр {cv(RED, 'DGHL')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp_glava_01.vis.json'))
