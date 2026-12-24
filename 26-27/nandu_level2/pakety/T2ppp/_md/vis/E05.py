"""Рисунки главы 5. Координаты — в кирпичах x (сторона квадрата), H = (0, 0), y вверх: верхний ряд 5 квадратов, нижний 4."""
import os
from ris import *
PT = {'H': (0, 0), 'L': (0, 2), 'T': (5, 2), 'G': (5, 1), 'F': (4, 1), 'R': (4, 0), 'E': (0, 1), 'K': (2, 0)}
# линии деталей и стороны двух треугольников; кортежи — точки чертежа без букв
SEG = ['HL', 'LT', 'TG', 'EG', 'HR', ('R', (4, 2))] + [((i, 0), (i, 2)) for i in (1, 2, 3)] + ['HT', 'KT', 'ET']
f = Ris(PT, SEG, U=15, pole=15, mw=478, off={'F': (3, 4.4), 'R': (3.2, 4.2)})
V = {}
V['б) Чему равна площадь HET?'] = f.uslovie()


def razmer_v(a, b, s, dx, col):
    """Размерная линия вертикального отрезка ab, вынесенная влево на dx единиц SVG."""
    (x, y1), (_, y2) = f.xy(a), f.xy(b)
    X = r2(x - dx)
    ln = lambda p, q, r, t: f"<line x1='{r2(p)}' y1='{q}' x2='{r2(r)}' y2='{t}' stroke='{col}' stroke-width='0.5'/>"
    return ln(X, y1, X, y2) + ln(X - 1, y1, X + 1, y1) + ln(X - 1, y2, X + 1, y2) + (
        f"<text x='{r2(X - 3)}' y='{r2((y1 + y2) / 2 + 1.1)}' fill='{col}' font-size='3.2' text-anchor='middle' font-weight='600'>{s}</text>")


xm = f.line('F', 'R', GOLD, 1.6) + f.met('F', 'R', 'x', 'p')          # исходное место x — сторона квадрата FR
HL = lambda col: f.line('H', 'L', col, 1.4) + razmer_v('H', 'L', '2x', 7, col)
LT = lambda col: f.line('L', 'T', col, 1.4) + f.met('L', 'T', '5x', 'v', col)
HK = lambda col: f.line('H', 'K', col, 1.5) + f.met('H', 'K', '2x', 'n', col)
HE = lambda col: f.line('H', 'E', col, 1.5) + f.met('H', 'E', 'x', 'l', col)

s = xm + LT(GOLD) + HK(GOLD) + HL(GOLD) + HE(GOLD)
V['HK = 2x, HL = 2x, HE = x, LT = 5x.'] = f.risunok(s, f"{cv(GOLD, 'x')} — сторона квадрата")

# а) LT ∥ HK: от T и от L до прямой HK одно и то же расстояние; перпендикуляра из T на чертеже нет — пунктир
s = f.poly('HKT', BLUE, .4) + f.line('K', (5, 0), BLUE, .6, True) + f.line('L', 'T', INK, .9)
s += f.line('T', (5, 0), RED, 1, True) + f.txt((5, .5), '2x', 4, 1.1, RED) + HL(RED) + HK(BLUE)
s += f.pryamoy('H', 'L', 'K') + f.pryamoy('L', 'H', 'T') + f.pryamoy((5, 0), 'T', 'K') + xm
V['от T до прямой HK такое же расстояние, как от L ⇒ высота из T равна HL = 2x.'] = f.risunok(
    s, f"а) площадь {cv(BLUE, 'HKT')}: основание HK, {cv(RED, 'высота')} равна HL")

# б) перпендикуляр TL падает на продолжение HE
s = f.poly('HET', GREEN, .4) + f.line('E', 'L', GREEN, .8, True) + LT(RED) + HE(GREEN) + f.pryamoy('L', 'H', 'T') + xm
V['отрезок LT = 5x, она падает на продолжение HE за точку E.'] = f.risunok(
    s, f"б) площадь {cv(GREEN, 'HET')}: основание HE, {cv(RED, 'высота')} LT")

s = f.poly('HLTGFR', VIO, .12, 1.3) + HL(VIO) + LT(VIO) + f.met('T', 'G', 'x', 'p', VIO) + f.met('G', 'F', 'x', 'v', VIO)
s += f.razmer('H', 'R', '4x', 7.5, VIO) + xm
V['TG = GF = FR = x, RH = 4x.'] = f.risunok(s, f"периметр {cv(VIO, 'HLTGFR')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp_glava_05.vis.json'))
