"""Рисунки главы 13: четыре вложенных треугольника LQW ⊃ FNZ ⊃ GPV ⊃ DHU, координаты в сантиметрах, y вверх."""
import os
from ris import *
V = {}
PT = {'L': (0, 0), 'Q': (10, 18), 'W': (18, 0), 'F': (4, 2), 'N': (8, 12.6), 'Z': (14, 1.5),
      'G': (5.1, 3), 'P': (8.2, 10.5), 'V': (12.3, 3), 'D': (6.3, 4.4), 'H': (8.55, 8.15), 'U': (10.8, 3.9)}
SEG = ['LQ', 'QW', 'WL', 'FN', 'NZ', 'ZF', 'GP', 'PV', 'VG', 'DH', 'HU', 'UD']
f = Ris(PT, SEG, U=7, pole=8, mw=540, off={
    'L': (-3, 3.5), 'Q': (0, -2.2), 'W': (3, 3.5), 'F': (-3, 3), 'N': (.8, -2), 'Z': (3.2, 3),
    'G': (-1.6, 4.2), 'P': (0, -1.8), 'V': (1.2, 4.2), 'D': (-1.4, 4), 'H': (0, -1.6), 'U': (.6, 4.2)})


def ramka(vnesh, vnutr, col, op=.4, w=1.1):
    """Закраска части между внешним и внутренним треугольником."""
    d = ' '.join('M' + ' L'.join('%s,%s' % f.xy(p) for p in k) + ' Z' for k in (vnesh, vnutr))
    return f"<path d='{d}' fill='{col}' fill-opacity='{op}' fill-rule='evenodd' stroke='{col}' stroke-width='{w}' stroke-linejoin='round'/>"


V['б) Чему равна площадь незакрашенной части треугольника LQW?'] = f.uslovie(
    ramka('LQW', 'FNZ', MUT, .4, .3) + ramka('GPV', 'DHU', MUT, .4, .3))
kontur = lambda t, c: f.poly(t, c, 0, 1.2)
V['S(LQW) = 3 · S(FNZ) = 3 · 6 · S(DHU) = 18 · S(DHU)'] = f.risunok(
    kontur('LQW', VIO) + kontur('FNZ', GREEN) + kontur('GPV', BLUE) + f.poly('DHU', GOLD, .5, 1.2),
    f"По площади {cv(BLUE, 'GPV')} больше {cv(GOLD, 'DHU')} в 3 раза, {cv(GREEN, 'FNZ')} в 6 раз, {cv(VIO, 'LQW')} в 18 раз")
V['площадь LQW равна 18 площадям DHU.'] = f.risunok(
    f.poly('LQW', VIO, .3, 1.2) + f.poly('DHU', GOLD, .5, 1.2), f"а) площадь {cv(VIO, 'LQW')}")
V['это весь треугольник LQW без закрашенной части; площадь закрашенной части дана.'] = f.risunok(
    ramka('FNZ', 'GPV', RED) + f.poly('DHU', RED, .4, 1.1), f"б) площадь {cv(RED, 'незакрашенной части')}")
V['закрасим рамки разными цветами.'] = f.risunok(
    ramka('LQW', 'FNZ', GREEN) + ramka('GPV', 'DHU', BLUE),
    f"{cv(GREEN, 'внешняя рамка')} и {cv(BLUE, 'внутренняя рамка')} вместе: 182 см²")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp_glava_13.vis.json'))
