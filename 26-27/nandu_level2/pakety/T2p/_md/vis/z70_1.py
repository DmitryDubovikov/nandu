"""Рисунки T2p-70-1. Координаты — в см: x = LC = 6, h = KC = 7, w = EH = 17; A = (0, 0), y вверх."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (18, 0), 'C': (18, 14), 'D': (0, 14), 'E': (12, 7), 'F': (30, 7), 'G': (30, 24), 'H': (12, 24),
      'K': (18, 7), 'L': (12, 14)}
OFF = {'A': (-3, 4), 'B': (0, 4.6), 'C': (3.2, 3.6), 'D': (-3.4, 1.2), 'E': (-2.6, -1.2), 'F': (3.4, 1.4), 'G': (3, -1.6),
       'H': (0, -2.2), 'K': (2.8, -1.6), 'L': (-2.4, 4.2)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'EF', 'FG', 'GH', 'HE', 'AE', 'BF', 'CG', 'DB', 'FH', 'HD'], U=4.2, off=OFF, mw=460)
P, Q = (30, 0), (0, 24)
V = {}
V['в) Чему равна площадь DBFH?'] = f.uslovie(mw=440)
xm = f.line('L', 'C', GOLD, 1.6) + f.met('L', 'C', 'x', 'v', GOLD, 3.6)          # исходное место x — LC

s = xm + f.line('D', 'L', GOLD) + f.met('D', 'L', '2x', 'v') + f.line('K', 'F', GOLD) + f.met('K', 'F', '2x', 'v', t=.6)
s += f.line('B', 'C', GREEN) + f.zas('K', True, GREEN) + f.met('K', 'C', 'h', 'p', GREEN) + f.met('B', 'K', 'h', 'l', GREEN, t=.6)
s += f.line('F', 'G', BLUE) + f.met('F', 'G', 'w', 'p', BLUE)
V['x = LC, h = KC = BK = EL, w = EH = FG.'] = f.risunok(s, f"{cv(GOLD, 'x')} = LC, {cv(GREEN, 'h')} = KC, {cv(BLUE, 'w')} = FG.")

def skobka_BC(col):
    """Размерная скобка на весь отрезок BC, слева от него; подпись 2h."""
    (X, Y1), (_, Y2) = f.xy('B'), f.xy('C')
    X = r2(X - 3.5)
    ln = lambda x1, y1, x2, y2: f"<line x1='{r2(x1)}' y1='{r2(y1)}' x2='{r2(x2)}' y2='{r2(y2)}' stroke='{col}' stroke-width='0.6'/>"
    return ln(X, Y1 - .6, X, Y2 + .9) + ln(X, Y1 - .6, X + 1.8, Y1 - .6) + ln(X, Y2 + .9, X + 1.8, Y2 + .9) + f.txt((18, 4.6), '2h', -6.6, 0, col)

s = f.poly('ABKE', RED, .35) + f.line('A', 'B', RED, 1.6) + f.line('E', 'K', RED, 1.6) + xm
s += f.met('A', 'B', '3x', 'n', RED) + f.met('E', 'K', 'x', 'v', RED) + f.met('B', 'K', 'h', 'p', RED, t=.6)
s += f.pryamoy('B', 'A', 'K') + f.pryamoy('K', 'E', 'B')
V['с основаниями AB = 3x и EK = x и высотой BK = h.'] = f.risunok(s, f"а) площадь {cv(RED, 'ABKE')}")

s = f.poly('BFGC', BLUE, .35) + f.line('B', 'C', BLUE, 1.6) + f.line('F', 'G', BLUE, 1.6) + f.line('K', 'F', BLUE, 0.9, True) + xm
s += skobka_BC(BLUE) + f.met('F', 'G', 'w', 'p', BLUE) + f.met('K', 'F', '2x', 'v', BLUE, t=.6)
s += f.pryamoy('K', 'B', 'F') + f.pryamoy('F', 'G', 'K')
V['с основаниями BC = 2h и FG = w и высотой KF = 2x.'] = f.risunok(s, f"б) площадь {cv(BLUE, 'BFGC')}")

def bolshaya(op=.35):
    s = f.poly('DBFH', VIO, .4) + ''.join(f.poly(t, GREEN, op, .6) for t in (['A', 'B', 'D'], ['B', P, 'F'], ['F', 'G', 'H'], ['H', Q, 'D']))
    s += ''.join(f.line(a, b, GREEN, 0.9, True) for a, b in (('B', P), (P, 'F'), ('D', Q), (Q, 'H')))
    return s + f.txt(P, 'P', 3, 4, GREEN, 3.4) + f.txt(Q, 'Q', -3, -1.6, GREEN, 3.4)
V['Продолжим AB и GF до встречи в точке P, а AD и GH до встречи в точке Q.'] = f.risunok(bolshaya(.22) + xm,
    f"в) {cv(VIO, 'DBFH')} внутри APGQ. Пунктиром достроены углы при {cv(GREEN, 'P и Q')}.")

s = bolshaya(.12) + xm + f.met('A', 'B', '3x', 'n', GREEN) + f.met('B', P, '2x', 'n', GREEN) + f.met(P, 'F', 'h', 'p', GREEN)
s += f.met('F', 'G', 'w', 'p', GREEN) + f.met(Q, 'H', '2x', 'v', GREEN) + f.met('D', Q, 'w − h', 'l', GREEN) + f.met('A', 'D', '2h', 'l', GREEN)
s += f.met('H', 'G', '3x', 'v', GREEN)
f.pole = 14
V['QH = DL = 2x, DQ = LH = EH − EL = w − h.'] = f.risunok(s, "Стороны APGQ: AP = 5x, PG = h + w.", mw=490)
f.pole = 9

def pr(t, niz, bok, col, key, imya):
    a, b, c, d = t
    s = f.poly(t, col, .35) + xm + f.met(a, b, niz, 'n', col) + (skobka_BC(col) if t == 'ABCD' else f.met(b, c, bok, 'p', col, t=.4))
    V[key] = f.risunok(s, f"прямоугольник {cv(col, imya)}")
pr('ABCD', '3x', '2h', RED, 'две стороны AB = 3x и две стороны BC = 2h.', 'ABCD')
pr('EKCL', 'x', 'h', GREEN, 'две стороны LC = x и две стороны KC = h.', 'EKCL')
pr('EFGH', '3x', 'w', BLUE, 'две стороны EF = 3x и две стороны EH = w.', 'EFGH')
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p-70-1.vis.json'))
