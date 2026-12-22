"""Рисунки главы 4. Координаты — в кирпичах x, y вверх.
Пример 1: DEFG 8 × 4 из плиток 2 × 1, HKLT внутри. Пример 2: ступенчатая MNUWVQ из квадратов, RWN, достроена точка Z."""
import os
from ris import *
V = {}
PINK, TILE = '#f58ac0', '#8495a6'


def linii(f, L, col, w):
    return ''.join(f.line(a, b, col, w) for a, b in L)


def usl(f, L, **kw):
    """Рисунок условия: границы деталей тоньше контура и сторон фигуры."""
    return f.uslovie(linii(f, L, TILE, .35), **kw)


def skobka(f, a, b, s, col, dx=-8):
    """Размерная скобка вертикального отрезка ab, вынесенная влево на |dx| единиц SVG."""
    (x, y1), (_, y2) = f.xy(a), f.xy(b)
    X = r2(x + dx)
    out = ''.join(f"<line x1='{p}' y1='{q}' x2='{u}' y2='{v}' stroke='{col}' stroke-width='0.5'/>" for p, q, u, v in
                  ((X, y1, X, y2), (X - 1, y1, X + 1, y1), (X - 1, y2, X + 1, y2)))
    return out + f"<text x='{r2(X - 3.4)}' y='{r2((y1 + y2) / 2 + 1.1)}' fill='{col}' font-size='3.2' text-anchor='middle' font-weight='600'>{s}</text>"


def shire(r, *args, **kw):
    """Рисунок с полями под боковую скобку: масштаб чертежа на экране прежний."""
    w = r.U * (r.x1 - r.x0)
    r.pole = 15
    out = r.risunok(*args, mw=round(r.mw * (w + 30) / (w + 18)), **kw)
    r.pole = 9
    return out


# ——— пример 1 ———
PT = {'D': (0, 0), 'E': (8, 0), 'F': (8, 4), 'G': (0, 4), 'H': (4, 0), 'K': (8, 1), 'L': (2, 4), 'T': (0, 3)}
f = Ris(PT, ['DE', 'EF', 'FG', 'GD', 'HK', 'KL', 'LT', 'TH'], U=10, mw=440)
L = [((i, 0), (i, 4)) for i in (2, 4, 6)] + [((0, j), (8, j)) for j in (1, 2, 3)]
G = linii(f, L, GRID, .35)
xm = f.line('T', 'G', GOLD, 1.6) + f.met('T', 'G', 'x', 'l')
V['Чему равна площадь HKLT?'] = usl(f, L, mw=440)
s = xm + f.razmer('D', 'E', '8x', 8, INK) + skobka(f, 'G', 'D', '4x', INK)
V['DE = 8x, DG = 4x, TG = x.'] = shire(f, s, f"{cv(GOLD, 'x')} = TG, короткая сторона плитки.", fon=G)
KUS = [('DHT', VIO), ('EKH', GREEN), ('FLK', RED), ('GTL', PINK)]
s = f.poly('HKLT', BLUE, .45) + ''.join(f.poly(p, c, .3, .7) for p, c in KUS) + xm
imena = ', '.join(cv(c, p) for p, c in KUS)
V['лишних кусков четыре: прямоугольные треугольники DHT, EKH, FLK и GTL.'] = f.risunok(s,
    f"площадь {cv(BLUE, 'HKLT')}: весь DEFG без {imena}", fon=G)
s = f.poly('DEFG', INK, 0) + xm + f.razmer('D', 'E', '8x', 8, INK) + f.razmer('G', 'F', '8x', -7, INK) + f.met('E', 'F', '4x', 'p', INK, t=.6)
s += skobka(f, 'G', 'D', '4x', INK)
V['две стороны по 8x и две стороны по 4x.'] = shire(f, s, f"периметр {cv(INK, 'DEFG')}", fon=G)
s = f.poly('HKLT', BLUE, .15) + ''.join(f.poly(p, c, .35, .7) for p, c in KUS) + xm
s += f.met('D', 'H', '4x', 'n', VIO) + f.met('D', 'T', '3x', 'l', VIO) + f.met('H', 'E', '4x', 'n', GREEN) + f.met('E', 'K', 'x', 'p', GREEN)
s += f.met('K', 'F', '3x', 'p', RED) + f.met('L', 'F', '6x', 'v', RED) + f.met('G', 'L', '2x', 'v', PINK)
V['Найдём площади DEFG и лишних кусков DHT, EKH, FLK, GTL.'] = f.risunok(s, f'Катеты кусков {imena}.', fon=G)

# ——— пример 2 ———
PT = {'M': (0, 0), 'N': (6, 0), 'U': (6, 5), 'W': (4, 5), 'V': (4, 3), 'Q': (0, 3), 'R': (0, 2)}
SEG = ['MN', 'NU', 'UW', 'WV', 'VQ', 'QM', 'RW', 'WN', 'NR']
off = {'V': (2.8, 4.2), 'Q': (-3.2, 0)}
f = Ris(PT, SEG, U=10, mw=360, off=off)
g = Ris(dict(PT, Z=(0, 5)), SEG, U=10, mw=360, off=dict(off, Q=(-3.2, 1.2)))
L = [((i, 0), (i, 3)) for i in (1, 2, 3)] + [((4, 0), (4, 3)), ((5, 0), (5, 5))]
L += [((0, j), (6, j)) for j in (1, 2)] + [((4, 3), (6, 3)), ((4, 4), (6, 4))]
G = linii(f, L, GRID, .35)
xk = f.line('R', 'Q', GOLD, 1.6) + f.met('R', 'Q', 'x', 'l')
V['Чему равна площадь RWN?'] = usl(f, L, mw=360)
s = xk + f.met('M', 'N', '6x', 'n', INK) + f.met('N', 'U', '5x', 'p', INK) + f.met('U', 'W', '2x', 'v', INK) + f.met('W', 'V', '2x', 'l', INK, t=.35)
s += f.met('V', 'Q', '4x', 'v', INK, t=.72) + f.met('M', 'R', '2x', 'l', INK)
V['MN = 6x, NU = 5x, MR = 2x, RQ = x.'] = f.risunok(s, f"{cv(GOLD, 'x')} = RQ, сторона квадрата.", fon=G)
s = f.poly('RWN', BLUE, .45) + xk
V['над отрезком VQ ⇒ большой фигуры вокруг RWN на чертеже нет.'] = f.risunok(s, f"площадь {cv(BLUE, 'RWN')}", fon=G)
dost = lambda c: g.line('Q', 'Z', c, .9, True) + g.line('W', 'Z', c, .9, True)
s = g.poly('RWN', BLUE, .45) + dost(INK) + xk
s += g.razmer('M', 'N', '6x', 8, INK) + g.met('N', 'U', '5x', 'p', INK)
V['MNUZ — прямоугольник, и RWN стоит внутри него.'] = g.risunok(s, 'Продолжения MQ и UW встречаются в точке Z.', fon=G, niz=5)
KUS = [('MNR', VIO), ('UWN', GREEN), ('ZRW', RED)]
imena = ', '.join(cv(c, p) for p, c in KUS)
s = g.poly('RWN', BLUE, .45) + ''.join(g.poly(p, c, .3, .7) for p, c in KUS) + xk
V['лишних кусков три: прямоугольные треугольники MNR, UWN и ZRW.'] = g.risunok(s, f"площадь {cv(BLUE, 'RWN')}: весь MNUZ без {imena}", fon=G)
s = g.poly('RWN', BLUE, .15) + ''.join(g.poly(p, c, .35, .7) for p, c in KUS)
s += g.met('M', 'N', '6x', 'n', VIO) + g.met('M', 'R', '2x', 'l', VIO) + g.met('N', 'U', '5x', 'p', GREEN) + g.met('W', 'U', '2x', 'v', GREEN)
s += g.met('Z', 'W', '4x', 'v', RED)
s += skobka(g, 'Z', 'R', '3x', RED)
s += g.line('R', 'Q', GOLD, 1.6)
V['Найдём площади MNUZ и лишних кусков MNR, UWN, ZRW.'] = shire(g, s, f'Катеты кусков {imena}.', fon=G)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp_glava_04.vis.json'))
