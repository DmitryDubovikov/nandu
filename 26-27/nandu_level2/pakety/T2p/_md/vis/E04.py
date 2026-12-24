"""Рисунки главы 4. Координаты — в кирпичах x, y вверх.
Пример 1: прямоугольник ABCD 12 × 6, KLMC внутри. Пример 2: ABCD 5 × 6 и BEFG 7 × 9 рядом, KGN, H достроена."""
import os
from ris import *
V = {}
PINK = '#f58ac0'      # BEFG; ABCD как отдельная фигура — светлая (INK), жёлтый только у кирпича x


def ujti(f, kuski, start=0.4):
    """Куски большой фигуры: синяя заливка куска исчезает (fo), остаётся цветной контур с заливкой послабее (fi)."""
    out = ''
    for i, (pts, col) in enumerate(kuski):
        d = start + 0.9 * i
        out += f"<g class='fi' style='--d:{d}s'>{f.poly(pts, col, .3, .7)}</g>"
        out += f"<g class='fo' style='--d:{d}s'>{f.poly(pts, BLUE, .45, 0)}</g>"
    return out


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


anim = lambda s: s.replace("class='st'", "class='fx st'", 1)

# ——— пример 1 ———
PT = {'A': (0, 0), 'B': (12, 0), 'C': (12, 6), 'D': (0, 6), 'K': (0, 1), 'L': (8, 0), 'M': (12, 3)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'KL', 'LM', 'KC'], U=6, mw=420, off={'K': (-3.2, -1.2)})
G = f.setka(0, 0, 12, 6)
xm = f.line('A', 'K', GOLD, 1.6) + f.txt((0, .5), 'x', -3, 1.1)      # исходное место x — отрезок AK
V['б) Чему равна площадь KLMC?'] = f.uslovie(mw=400)
s = xm + f.met('K', 'D', '5x', 'l') + f.met('A', 'L', '8x', 'n') + f.met('L', 'B', '4x', 'n')
s += f.met('B', 'M', '3x', 'p') + f.met('M', 'C', '3x', 'p') + f.met('D', 'C', '12x', 'v')
V['AB = 12x, BC = 6x, сетка с шагом x.'] = f.risunok(s, f"{cv(GOLD, 'x')} = AK; все точки стоят в узлах сетки.", fon=G)
KDC = f.met('K', 'D', '5x', 'l', RED) + f.met('D', 'C', '12x', 'v', RED)
V['с катетами KD = 5x и DC = 12x.'] = f.risunok(f.poly('KDC', RED, .4) + KDC + xm, f"а) площадь {cv(RED, 'KDC')}", fon=G)
KUS = [('AKL', VIO), ('LBM', GREEN), ('KDC', RED)]
s = f.poly('KLMC', BLUE, .45) + ujti(f, KUS) + f.poly('KLMC', BLUE, 0) + xm
V['лишних кусков три: прямоугольные треугольники AKL, LBM и KDC.'] = anim(f.risunok(s,
    f"б) площадь {cv(BLUE, 'KLMC')}: из ABCD уходят {cv(VIO, 'AKL')}, {cv(GREEN, 'LBM')}, {cv(RED, 'KDC')}.", fon=G))
s = f.poly('ABCD', INK, 0) + f.razmer('A', 'B', '12x', 8, INK) + f.razmer('D', 'C', '12x', -7, INK) + razmer_v(f, 'A', 'D', '6x', -8, INK) + razmer_v(f, 'B', 'C', '6x', 8, INK) + xm
V['две стороны по 12x и две стороны по 6x.'] = shire(f, s, f"периметр {cv(INK, 'ABCD')}", fon=G)
s = ''.join(f.poly(p, c_, .35, .7) for p, c_ in KUS) + f.poly('KLMC', BLUE, .15) + KDC + xm
s += f.met('A', 'L', '8x', 'n', VIO) + f.met('L', 'B', '4x', 'n', GREEN) + f.met('B', 'M', '3x', 'p', GREEN)
V['Для б) найдём площади ABCD и лишних кусков AKL, LBM, KDC.'] = f.risunok(s, f"Катеты кусков {cv(VIO, 'AKL')}, {cv(GREEN, 'LBM')}, {cv(RED, 'KDC')}.", fon=G)

# ——— пример 2 ———
PT = {'A': (0, 0), 'B': (5, 0), 'E': (12, 0), 'C': (5, 6), 'D': (0, 6), 'G': (5, 9), 'F': (12, 9), 'K': (0, 2), 'N': (12, 8)}
SEG = ['AE', 'EF', 'FG', 'GB', 'AD', 'DC', 'KG', 'GN', 'KN']
off = {'D': (-3.2, 0), 'G': (-2.4, -2.2), 'C': (3, 3.6), 'K': (-3.2, 1.2), 'N': (3.2, 1.6)}
f = Ris(PT, SEG, U=6, mw=420, off=off)
P2 = dict(PT, H=(0, 9))
g = Ris(P2, SEG, U=6, mw=420, off=dict(off, G=(0, -2.2), D=(-3.2, 1.2)))
G = f.setka(0, 0, 5, 6) + f.setka(5, 0, 12, 9)
GH = f.setka(0, 0, 12, 9)
xk = lambda r: r.line('N', 'F', GOLD, 1.6) + r.txt((12, 8.5), 'x', 3, .6)      # исходное место x — отрезок FN
V['б) Чему равна площадь KGN?'] = f.uslovie(mw=400)
s = xk(f) + f.met('A', 'B', '5x', 'n') + f.met('B', 'E', '7x', 'n') + f.met('A', 'K', '2x', 'l') + f.met('K', 'D', '4x', 'l')
s += f.met('B', 'C', '6x', 'p', t=.18) + f.met('C', 'G', '3x', 'p', t=.62) + f.met('E', 'N', '8x', 'p')
V['AB = 5x, BE = 7x, BC = 6x, BG = 9x, сетка с шагом x.'] = f.risunok(s, f"{cv(GOLD, 'x')} = AB : 5; все точки стоят в узлах сетки.", fon=G)
s = f.poly('BEFG', PINK, 0) + f.razmer('B', 'E', '7x', 8, PINK) + f.razmer('G', 'F', '7x', -7, PINK) + razmer_v(f, 'E', 'F', '9x', 8, PINK) + xk(f)
V['две стороны по 7x и две стороны по 9x.'] = shire(f, s, f"а) периметр {cv(PINK, 'BEFG')}", fon=G)

dr = lambda a, b, d: g.line(a, b, GOLD, 1.1, cls=f" class='dr' pathLength='100' style='--d:{d}s;--dur:1s'")
s = f"<g>{g.poly('KGN', BLUE, .45)}</g>" + dr('D', 'H', .3) + dr('G', 'H', .3)
s = f"<g class='fi' style='--d:1.3s'>{g.setka(0, 6, 5, 9)}</g>" + s + xk(g)      # угол, H и длины — после того как прямые дошли до встречи
hx, hy = g.xy('H')
s += (f"<g class='fi' style='--d:1.3s'>{g.met('D', 'H', '3x', 'l')}{g.met('H', 'G', '5x', 'v')}"
      f"<circle cx='{hx}' cy='{hy}' r='0.75' fill='{GOLD}'/>{g.txt('H', 'H', *g.off['H'], GOLD, 3.4)}</g>")
g0 = Ris(PT, SEG, U=6, mw=420, off=g.off)      # тот же чертёж без точки H
V['HD = GC = 3x, HG = DC = 5x.'] = anim(g0.risunok(s, f"Продолжение AD и продолжение FG встречаются в точке {cv(GOLD, 'H')}.", fon=G))
KUS = [('AENK', VIO), ('HKG', RED), ('GFN', GREEN)]
s = g.poly('KGN', BLUE, .45) + ujti(g, KUS) + g.poly('KGN', BLUE, 0) + xk(g)
V['ещё два лишних куска — прямоугольные треугольники HKG и GFN.'] = anim(g.risunok(s,
    f"б) площадь {cv(BLUE, 'KGN')}: из AEFH уходят {cv(VIO, 'AENK')}, {cv(RED, 'HKG')}, {cv(GREEN, 'GFN')}.", fon=GH))
s = f.poly('ABCD', INK, .25) + f.met('A', 'B', '5x', 'n', INK) + razmer_v(f, 'A', 'D', '6x', -8, INK) + xk(f)
V['со сторонами AB = 5x и BC = 6x.'] = shire(f, s, f"площадь {cv(INK, 'ABCD')}", fon=G)
s = ''.join(g.poly(p, c_, .35, .7) for p, c_ in KUS) + g.poly('KGN', BLUE, .15) + xk(g)
s += g.met('A', 'K', '2x', 'l', VIO) + g.met('E', 'N', '8x', 'p', VIO) + g.razmer('A', 'E', '12x', 8, VIO)
s += razmer_v(g, 'K', 'H', '7x', -8, RED) + g.met('H', 'G', '5x', 'v', RED) + g.met('G', 'F', '7x', 'v', GREEN)
V['HK = HD + KD = 3x + 4x = 7x'] = shire(g, s, f"Куски {cv(VIO, 'AENK')}, {cv(RED, 'HKG')}, {cv(GREEN, 'GFN')}.", fon=GH, niz=6)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p_glava_04.vis.json'))
