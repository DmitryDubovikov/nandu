"""T2-O-1: треугольник ABC (AB = AC) и прямоугольник BCFG под ним. Координаты в кирпичах x, y вверх."""
import os
from ris import *
H = (12 ** 2 - 4.5 ** 2) ** .5      # высота ABC
PT = {'A': (4.5, H), 'B': (0, 0), 'C': (9, 0), 'D': (1.5, H / 3), 'F': (9, -4), 'G': (0, -4)}
f = Ris(PT, ['AB', 'BC', 'CA', 'CF', 'FG', 'GB'], U=5.5, mw=280,
        off={'B': (-3.4, 1.2), 'C': (3.4, 1.2), 'D': (-3.4, 0.6)})
V = {'б) Чему равна длина отрезка AD?': f.uslovie(mw=280)}


def delenia(a, b, n, col=GOLD, h=1.2):
    """Засечки поперёк отрезка ab через каждый кирпич, вместе с концами."""
    (x1, y1), (x2, y2) = f.xy(a), f.xy(b)
    d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    ex, ey = -(y2 - y1) / d * h, (x2 - x1) / d * h
    out = ''
    for i in range(n + 1):
        X, Y = x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n
        out += f"<line x1='{r2(X - ex)}' y1='{r2(Y - ey)}' x2='{r2(X + ex)}' y2='{r2(Y + ey)}' stroke='{col}' stroke-width='0.6' stroke-linecap='round'/>"
    return out


s = f.poly('ABC', BLUE, .18) + f.line('D', 'B', GREEN, 1.1) + f.line('B', 'G', GREEN, 1.1)
s += delenia('A', 'B', 12) + delenia('A', 'C', 12) + delenia('B', 'C', 9) + delenia('B', 'G', 4)
s += f.line('B', (1, 0), GOLD, 1.7) + f.txt((.5, 0), 'x', 0, 5)
s += f.txt((3, H * 2 / 3), '8x', -5.2, 0.4, BLUE) + f.txt((.75, H / 6), '4x', -5.2, 0.4, GREEN) + f.txt((6.75, H / 2), '12x', 6.4, 0.4, BLUE)
s += f.txt((4.5, 0), '9x', 0, 5, BLUE) + f.txt((0, -2), '4x', -5.2, 1.1, GREEN)
V['P(ABC) = AB + AC + BC = 12x + 12x + 9x = 99'] = f.risunok(
    s, f"{cv(GOLD, 'x')} = AB : 12, периметр {cv(BLUE, 'ABC')} в кирпичах, {cv(GREEN, 'BG = DB')}.", mw=280)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2-O-1.vis.json'))
