"""Рисунки условия T2ppp-O-3. Координаты — в шагах сетки x, y вверх: квадрат HNSW 4 × 4."""
import os
from ris import *
V = {}
PT = {'H': (0, 0), 'N': (4, 0), 'S': (4, 4), 'W': (0, 4), 'D': (3, 0), 'G': (0, 1), 'L': (1, 2)}
SEG = ['HN', 'NS', 'SW', 'WH', 'DL', ((4, 3), (2, 1)), ((1, 4), (3, 2)), ('G', (2, 3)), ((2, 1), (2, 3))]
f = Ris(PT, SEG, U=16, mw=340, off={'L': (-2.4, -2)})
def tochka(p, col):
    X, Y = f.xy(p)
    return f"<circle cx='{X}' cy='{Y}' r='0.75' fill='{col}'/>"
TOCH = [(i, y) for i in (1, 2, 3) for y in (0, 4)] + [(x, i) for i in (1, 2, 3) for x in (0, 4)]
toch = lambda col: ''.join(tochka(p, col) for p in TOCH)
V['б) Чему равна площадь одного треугольника?'] = f.uslovie(toch(LAB))
KL = [[(i, 0), (i + 1, 0), (i + 1, 1), (i, 1)] for i in (0, 1)]
PO = [[(2, 0), (3, 0), (2, 1)], [(0, 1), (1, 1), (1, 2)], [(1, 1), (2, 1), (1, 2)]]
s = f.chertezh(INK, .5) + toch(MUT) + ''.join(f.poly(P, BLUE, .45) for P in KL) + ''.join(f.poly(P, GREEN, .45) for P in PO)
s += f.line('H', (1, 0), GOLD, 1.6) + f.met('H', (1, 0), 'x', 'n')
V['S(HDLG) = 2 · S(клетки) + 3 · S(половины клетки) = 2x² + 3 · (x² : 2) = 350'] = f.risunok(
    s, f"HDLG: {cv(BLUE, 'две клетки')} и {cv(GREEN, 'три половины')}", fon=f.setka(0, 0, 4, 4, '#566677', .35))
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp-O-3.vis.json'))
