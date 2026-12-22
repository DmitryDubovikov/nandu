"""Рисунки главы 3. Координаты — в см, y вверх. Пример 1: x = 12. Пример 2: x = 24, w = 15, v = 26."""
import os
from ris import *
V = {}


def u(f, a, b, s, d, col, t=.5):
    """Метка s у отрезка ab: d — отступ в единицах SVG влево от направления a → b (на экране)."""
    (x1, y1), (x2, y2) = f.xy(a), f.xy(b)
    n = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    A, B = f.PT[a], f.PT[b]
    m = (A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t)
    return f.txt(m, s, (y2 - y1) / n * d, -(x2 - x1) / n * d + 1.1, col)


def kontur(f, p, col=LAB, w=1.4):
    return ''.join(f.line(a, b, col, w) for a, b in zip(p, p[1:]))


# ——— Пример 1: треугольник ABE, квадрат BCDE, прямоугольник CHGD ———
r = 3 ** .5 / 2
PT = {'A': (-12 * r, 6), 'B': (0, 0), 'C': (12, 0), 'D': (12, 12), 'E': (0, 12), 'H': (36, 0), 'G': (36, 12)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DE', 'EA', 'BE', 'CH', 'HG', 'GD'], U=2.3, mw=460,
        off={'A': (-3.2, 1.2), 'B': (-1, 4.6), 'C': (0, 4.6), 'D': (0, -2.2), 'E': (-1, -2.2), 'H': (2.6, 4.2), 'G': (2.6, -1.6)})
V['б) Чему равен периметр ABCDE?'] = f.uslovie()
xm = f.line('C', 'D', GOLD, 1.6) + u(f, 'C', 'D', 'x', -3, GOLD)         # исходное место x — CD
dl = lambda col: u(f, 'C', 'H', '2x', -4, col) + u(f, 'D', 'G', '2x', 3, col)

s = kontur(f, 'EABC', BLUE, 1.1) + f.line('D', 'E', BLUE) + f.line('B', 'E', BLUE) + f.line('H', 'G', BLUE)
s += f.line('C', 'H', GREEN) + f.line('G', 'D', GREEN) + dl(GREEN) + xm
s += u(f, 'A', 'B', 'x', -3.2, BLUE) + u(f, 'A', 'E', 'x', 3.2, BLUE) + u(f, 'B', 'E', 'x', -3, BLUE)
s += u(f, 'B', 'C', 'x', -4, BLUE) + u(f, 'E', 'D', 'x', 3, BLUE) + u(f, 'H', 'G', 'x', -3, BLUE)
V['остальные семь отрезков чертежа равны x.'] = f.risunok(
    s, f"{cv(GOLD, 'x')} = CD; {cv(BLUE, 'синие')} отрезки равны x, {cv(GREEN, 'зелёные')} — 2x")

s = f.poly('CHGD', GREEN, .3) + dl(GREEN) + u(f, 'H', 'G', 'x', -3, GREEN) + xm
V['CHGD две стороны по 2x и две стороны по x.'] = f.risunok(s, f"а) периметр {cv(GREEN, 'CHGD')}")

s = f.poly('ABE', RED, .25, .3) + f.poly('BCDE', BLUE, .25, .3) + kontur(f, 'ABCDEA') + f.line('B', 'E', LAB, .7, True)
s += u(f, 'A', 'B', 'x', -3.2, LAB) + u(f, 'A', 'E', 'x', 3.2, LAB) + u(f, 'B', 'C', 'x', -4, LAB) + u(f, 'E', 'D', 'x', 3, LAB) + u(f, 'C', 'D', 'x', -3, LAB)
V['в периметр ABCDE отрезок BE не входит.'] = f.risunok(
    s, f"б) периметр ABCDE: {cv(LAB, 'край')} — пять отрезков, пунктир внутри — BE")

s = f.poly('ABE', RED, .25, .3) + f.poly('BCDE', BLUE, .25, .3) + f.poly('CHGD', GREEN, .25, .3) + kontur(f, 'ABCHGDEA')
s += f.line('B', 'E', LAB, .7, True) + f.line('C', 'D', LAB, .7, True) + dl(LAB)
s += u(f, 'A', 'B', 'x', -3.2, LAB) + u(f, 'A', 'E', 'x', 3.2, LAB) + u(f, 'B', 'C', 'x', -4, LAB) + u(f, 'E', 'D', 'x', 3, LAB)
s += u(f, 'H', 'G', 'x', -3, LAB)
V['в периметр ABHGE отрезки BE и CD не входят.'] = f.risunok(
    s, f"периметр ABHGE: {cv(LAB, 'край')} — семь отрезков, пунктиром внутри — BE и CD")

# ——— Пример 2: треугольники ABD и BCD с общей стороной BD, равносторонний BCE ———
q = (15 ** 2 - 12 ** 2) ** .5
t = (26 ** 2 - 12 ** 2) ** .5
PT2 = {'A': (0, 0), 'B': (q, -12), 'D': (q, 12), 'C': (q + t, 0), 'E': (q + t / 2 + 12 * r, -6 - t * r)}
g = Ris(PT2, ['AB', 'BC', 'CD', 'DA', 'BD', 'BE', 'EC'], U=2.4, mw=400,
        off={'A': (-3.2, 1.2), 'B': (-2.4, 4), 'D': (0, -2.2), 'C': (3.2, 1.2), 'E': (0, 4.6)})
V['б) Чему равен периметр ABECD?'] = g.uslovie()
xb = g.line('B', 'D', GOLD, 1.6) + u(g, 'B', 'D', 'x', -3, GOLD)

wm = lambda t='w', col=GREEN: u(g, 'A', 'B', t, -3.4, col) + u(g, 'A', 'D', t, 3.4, col)
vm = lambda t='v', col=BLUE: u(g, 'B', 'E', t, -3.4, col) + u(g, 'C', 'E', t, 3.4, col) + u(g, 'D', 'C', t, 3.4, col)
s = kontur(g, 'BAD', GREEN, 1.1) + kontur(g, 'DCB', BLUE, 1.1) + kontur(g, 'BEC', BLUE, 1.1) + xb + wm() + vm() + u(g, 'B', 'C', 'v', 3, BLUE)
V['BC = CD = BE = EC = v, отрезок BD = x.'] = g.risunok(s, f"{cv(GREEN, 'w')} = AB; {cv(BLUE, 'v')} = BC; {cv(GOLD, 'x')} = BD")

s = g.poly('ABD', GREEN, .15, .4) + g.line('A', 'B', GREEN, 1.8) + u(g, 'A', 'B', 'w', -3.4, GREEN)
V['AB = w — сторона треугольника ABD.'] = g.risunok(s, f"а) длина {cv(GREEN, 'AB')}")

s = kontur(g, 'BAD', GREEN) + kontur(g, 'BECD', BLUE) + g.line('B', 'C', LAB, .7, True) + g.line('B', 'D', LAB, .7, True) + wm() + vm()
V['BE = v, EC = v, CD = v и DA = w.'] = g.risunok(s, 'б) периметр ABECD; пунктир внутри — BC и BD')


def vnutr(tri, d=0.75):
    """Контур треугольника, сдвинутый внутрь на d: у общего отрезка BD видны две линии, по одной от каждого куска."""
    P = [PT2[k] for k in tri]
    L = lambda i, j: ((P[i][0] - P[j][0]) ** 2 + (P[i][1] - P[j][1]) ** 2) ** .5
    a = [L(1, 2), L(0, 2), L(0, 1)]
    c = [sum(a[i] * P[i][j] for i in range(3)) / sum(a) for j in (0, 1)]
    S2 = abs((P[1][0] - P[0][0]) * (P[2][1] - P[0][1]) - (P[2][0] - P[0][0]) * (P[1][1] - P[0][1]))
    k = 1 - d / (S2 / sum(a))
    return [(c[0] + (p[0] - c[0]) * k, c[1] + (p[1] - c[1]) * k) for p in P]


s = g.poly(vnutr('ABD'), GREEN, .15, 1.1) + g.poly(vnutr('BCD'), BLUE, .2, 1.1)
s += g.txt((q * .62, 0), '54', 0, 1.2, GREEN, 3.8) + g.txt((q + 8, 0), '76', 0, 1.2, BLUE, 3.8)
V['а на краю ABCD отрезка BD нет.'] = g.risunok(
    s, f"Периметры {cv(GREEN, 'ABD (54)')} и {cv(BLUE, 'BCD (76)')}: у BD две линии")

s = g.poly('ABD', GREEN, .25) + wm() + g.line('B', 'D', GOLD, 1.6) + u(g, 'B', 'D', '24', -4.4, GOLD)
V['AB = w, AD = w и BD = 24.'] = g.risunok(s, f"периметр {cv(GREEN, 'ABD')}")

s = g.poly('BCD', BLUE, .25) + g.line('B', 'D', GOLD, 1.6) + u(g, 'B', 'D', '24', 4.4, GOLD)
s += u(g, 'D', 'C', 'v', 3.4, BLUE) + u(g, 'B', 'C', 'v', -3.4, BLUE)
V['BC = v, CD = v и BD = 24.'] = g.risunok(s, f"периметр {cv(BLUE, 'BCD')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2_glava_03.vis.json'))
