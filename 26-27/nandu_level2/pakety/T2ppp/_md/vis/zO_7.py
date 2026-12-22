"""Рисунки условия T2ppp-O-7. Координаты — в кирпичах x = TR, y вверх: флаг EHRV 5 × 3, EH — верхняя сторона."""
import os
from ris import *
V = {}
PT = {'E': (0, 3), 'M': (1, 3), 'H': (5, 3), 'T': (5, 1), 'R': (5, 0), 'W': (1, 0), 'V': (0, 0), 'J': (1, 1)}
SEG = ['EH', 'HR', 'RV', 'VE', 'MW', 'JT']
f = Ris(PT, SEG, U=16, mw=420, off={'J': (-2.8, 1.2)})
V['б) Чему равен периметр куска JTRW?'] = f.uslovie()
s = f.poly('MHTJ', BLUE, .3, .8) + f.line('T', 'R', GOLD, 1.4) + f.line('E', 'M', GOLD, 1.4)
s += f.met('E', 'M', 'x', 'v') + f.met('M', 'H', '4x', 'v', BLUE) + f.met('H', 'T', '2x', 'p', BLUE) + f.met('T', 'R', 'x', 'p')
V['P(MHTJ) = 2 · (MH + HT) = 2 · (4x + 2x) = 108'] = f.risunok(
    s, f"{cv(GOLD, 'TR = EM = x')}, у куска {cv(BLUE, 'MHTJ')} стороны {cv(BLUE, '4x и 2x')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp-O-7.vis.json'))
