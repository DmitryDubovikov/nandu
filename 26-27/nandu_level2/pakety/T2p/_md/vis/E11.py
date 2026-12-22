"""Рисунки главы 11. Координаты в см: M = (0, 0), прямая AD горизонтальна, основание BC вертикально, y вверх."""
import os
from ris import *
PT = {'A': (-36, 0), 'B': (0, 15), 'C': (0, -15), 'D': (12, 0), 'E': (0, -10), 'M': (0, 0)}
f = Ris(PT, ['AB', 'AC', 'BC', 'AD', 'BD', 'AE', 'ED'], U=1.6, mw=400, off={'M': (3, -1.6), 'E': (3, 3)})
ROZ = '#f78fc4'      # треугольник ABC; ABM — синий, ACM — зелёный, ABD — красный, AED — фиолетовый
V = {}
V['б) Чему равна площадь ABDE?'] = f.uslovie(mw=380)
ugol = lambda a, b, col=INK: f.pryamoy('M', a, b, col, 2)


def ravny(a, b, n, col):
    """n коротких чёрточек поперёк середины отрезка ab: знак равных отрезков."""
    (x1, y1), (x2, y2) = f.xy(a), f.xy(b)
    d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    out = ''
    for i in range(n):
        k = (i - (n - 1) / 2) * 1.3
        X, Y = (x1 + x2) / 2 + ux * k, (y1 + y2) / 2 + uy * k
        out += f"<line x1='{r2(X - uy * 1.6)}' y1='{r2(Y + ux * 1.6)}' x2='{r2(X + uy * 1.6)}' y2='{r2(Y - ux * 1.6)}' stroke='{col}' stroke-width='0.6' stroke-linecap='round'/>"
    return out


s = f.poly('ABM', BLUE, .4) + f.poly('ACM', GREEN, .4) + f.line('A', 'M', GOLD, 1.3)
s += ravny('A', 'B', 1, LAB) + ravny('A', 'C', 1, LAB) + ravny('B', 'M', 2, LAB) + ravny('M', 'C', 2, LAB)
s += ugol('A', 'B') + ugol('A', 'C')
V['при сгибе по AM треугольник ABM ложится на ACM.'] = f.risunok(
    s, f"{cv(GOLD, 'AM')} — линия сгиба; {cv(BLUE, 'ABM')} ложится на {cv(GREEN, 'ACM')}")

s = f.poly('ABC', ROZ, .4) + f.line('B', 'C', ROZ, 1.3) + f.line('A', 'M', GOLD, 1.3) + ugol('A', 'B')
V['у ABC основание BC и высота AM.'] = f.risunok(s, f"а) площадь {cv(ROZ, 'ABC')}, высота {cv(GOLD, 'AM')}")
s = f.poly('ABD', RED, .4) + f.poly('AED', VIO, .4) + f.line('A', 'D', INK, 1.1)
s += f.line('B', 'M', GOLD, 1.3) + f.line('M', 'E', GOLD, 1.3) + ugol('A', 'B') + ugol('A', 'E')
V['высота ABD равна BM, высота AED равна ME.'] = f.risunok(
    s, f"б) площадь ABDE: {cv(RED, 'ABD')} и {cv(VIO, 'AED')}, высоты {cv(GOLD, 'BM')} и {cv(GOLD, 'ME')}")

s = f.poly('ABC', ROZ, .15, 1.2) + f.met('A', 'B', '39', 'v', ROZ) + f.txt((-18, -7.5), '39', 0, 5.4, ROZ)
V['в периметр ABC входят AB = 39, AC = 39 и BC.'] = f.risunok(s, f"периметр {cv(ROZ, 'ABC')}: AB, AC и BC")
s = f.poly('ABM', BLUE, .3, 1.2) + f.met('A', 'B', '39', 'v', BLUE) + f.met('A', 'M', 'AM', 'n', BLUE) + f.met('M', 'B', '15', 'p', BLUE, t=.45)
V['в периметр ABM входят AB = 39, BM = 15 и AM.'] = f.risunok(s, f"периметр {cv(BLUE, 'ABM')}: AB, BM и AM")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p_glava_11.vis.json'))
