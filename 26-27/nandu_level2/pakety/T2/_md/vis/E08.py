"""Рисунки главы 8. Координаты — в см, y вверх: лист 44 × 30, вырезы 6 × 6."""
import os
from ris import *
V = {}
X, W, H = 6, 44, 30
PT = {'A': (0, 0), 'B': (W, 0), 'C': (W, H), 'D': (0, H), 'E': (25, H), 'F': (25, H - X), 'G': (25 + X, H - X), 'H': (25 + X, H)}
def kontur(niz, prav, verh, lev):
    """Вершины края против часовой стрелки от A; списки — начала вырезов на сторонах AB, BC, CD, DA."""
    p = [(0, 0)]
    for a in sorted(niz): p += [(a, 0), (a, X), (a + X, X), (a + X, 0)]
    p.append((W, 0))
    for a in sorted(prav): p += [(W, a), (W - X, a), (W - X, a + X), (W, a + X)]
    p.append((W, H))
    for a in sorted(verh, reverse=True): p += [(a + X, H), (a + X, H - X), (a, H - X), (a, H)]
    p.append((0, H))
    for a in sorted(lev, reverse=True): p += [(0, a + X), (X, a + X), (X, a), (0, a)]
    return p
def otr(p): return [(p[i], p[(i + 1) % len(p)]) for i in range(len(p))]
K = kontur([9.5], [14.5], [25], [7.5])
OFF = {'E': (-1.6, -2.2), 'H': (1.6, -2.2), 'F': (-2.6, 3.6), 'G': (2.6, 3.6)}
f = Ris(PT, otr(K), U=1.7, mw=460, off=OFF, pole=14)
def stenki(k, col=GOLD, w=1.3):
    """Отрезки края, которые идут от стороны листа внутрь."""
    out = ''
    for (a, b) in otr(k):
        vn = lambda q: 0 < q[0] < W and 0 < q[1] < H
        if vn(a) != vn(b): out += f.line(a, b, col, w)
    return out
FON = f.poly(K, INK, .07, 0)

V['б) В сторонах ABCD сделали ещё несколько таких же вырезов, они тоже не доходят до углов и до других вырезов. Периметр фигуры стал равен 232 см. Сколько вырезов стало всего?'] = f.uslovie(FON)

s = f.line('E', 'F', GOLD, 1.3) + f.line('F', 'G', GOLD, 1.3) + f.line('G', 'H', GOLD, 1.3)
s += f.met('F', 'G', 'x', 'n') + f.met('E', 'F', 'x', 'l') + f.met('G', 'H', 'x', 'p')
s += f.razmer('A', 'B', '44', 7, MUT)
(xb, yb), (xc, yc) = f.xy('B'), f.xy('C')
s += ''.join(f"<line x1='{r2(p)}' y1='{r2(q)}' x2='{r2(u)}' y2='{r2(v)}' stroke='{MUT}' stroke-width='0.5'/>" for p, q, u, v in
             ((xb + 6, yb, xb + 6, yc), (xb + 5, yb, xb + 7, yb), (xb + 5, yc, xb + 7, yc))) + f.txt((W, 15), '30', 10, 1.1, MUT)
V['EF = FG = GH = EH = x, AB = CD = 44, BC = DA = 30.'] = f.risunok(s, f"{cv(GOLD, 'x')} — сторона каждого выреза", fon=FON, niz=4)

s = f.line('D', 'E', INK, 1.1) + f.line('H', 'C', INK, 1.1) + f.line('E', 'F', GOLD, 1.5) + f.line('G', 'H', GOLD, 1.5) + f.line('F', 'G', BLUE, 1.5)
s += f.line('E', 'H', BLUE, .8, True) + f.met('F', 'G', 'дно', 'n', BLUE) + f.met('E', 'F', 'x', 'l') + f.met('G', 'H', 'x', 'p')
V['дно FG заменило EH, и периметр стал больше только на две стенки EF и GH.'] = f.risunok(
    s, f"{cv(BLUE, 'дно FG')} равно {cv(BLUE, 'отрезку EH')}, прибавились только {cv(GOLD, 'стенки EF и GH')}", fon=FON)

s = f.poly('EFGH', GOLD, .3, 0) + f.line('F', 'G', GOLD, 1.3) + f.met('F', 'G', 'x', 'n')
V['сторона выреза EFGH равна x.'] = f.risunok(s, f"а) сторона {cv(GOLD, 'выреза EFGH')}", fon=FON)

met4 = ''.join(f.txt((a, b), 'x', *d) for a, b, d in (      # x у каждой стенки
    (25, H - 3, (-3.2, 1.1)), (31, H - 3, (3.2, 1.1)), (9.5, 3, (-3.2, 1.1)), (15.5, 3, (3.2, 1.1)),
    (3, 13.5, (0, -1.8)), (3, 7.5, (0, 3.6)), (W - 3, 20.5, (0, -1.8)), (W - 3, 14.5, (0, 3.6))))
V['сколько раз 2x укладывается во всей прибавке к периметру ABCD.'] = f.risunok(stenki(K) + met4, f"б) сколько вырезов стало всего: каждый прибавляет две {cv(GOLD, 'стенки')}", fon=FON)

s = ''.join(f.line(a, b, VIO, 1.1) for a, b in (('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'A'))) + stenki(K) + met4
V['вырезов четыре ⇒ к периметру ABCD прибавилось четыре раза по 2x.'] = f.risunok(
    s, f"{cv(VIO, 'периметр ABCD')} и четыре раза по две {cv(GOLD, 'стенки')}", fon=FON)

K8 = kontur([9.5, 22, 33], [14.5], [9, 25], [7.5])      # четыре прежних выреза на своих местах
g = Ris(PT, otr(K8), U=1.7, mw=460, off={'E': (-1.6, -2.2), 'H': (1.6, -2.2), 'F': (-2.6, 2.4), 'G': (2.6, 2.4)})
s = stenki(K8, GREEN) + stenki(K)
for i, (a, b) in enumerate([(12, H), (28, H), (W, 17.5), (36, 0), (25, 0), (12.5, 0), (0, 10.5)], 1):
    d = (0, 6.2) if b == H else (0, -4) if b == 0 else (5.1, 1.1) if a == 0 else (-5.1, 1.1)
    s += g.txt((a, b), str(i), *d, GREEN if i in (1, 4, 5) else GOLD)
V['число вырезов = (232 − 148) : (2x) = 84 : 12 = 7'] = g.risunok(
    s, f"б) например, так: {cv(GOLD, 'четыре прежних выреза')} и {cv(GREEN, 'три новых')}", fon=g.poly(K8, INK, .07, 0))
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2_glava_08.vis.json'))
