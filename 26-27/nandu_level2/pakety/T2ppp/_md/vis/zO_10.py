"""Рисунки условия T2ppp-O-10. Координаты — в сантиметрах, y вверх: HPRV 14 × 20, экран EJSZ 10 × 13, края рамки 2, 2, 2 и 5."""
import os
from ris import *
V = {}
PT = {'H': (0, 0), 'P': (14, 0), 'R': (14, 20), 'V': (0, 20), 'E': (2, 5), 'J': (12, 5), 'S': (12, 18), 'Z': (2, 18)}
SEG = ['HP', 'PR', 'RV', 'VH', 'EJ', 'JS', 'SZ', 'ZE']
f = Ris(PT, SEG, U=5, mw=270, off={'E': (2.8, -1.6), 'J': (-2.8, -1.6), 'S': (-2.8, 4.2), 'Z': (2.8, 4.2)})


def ramka(col, op):
    d = ' '.join('M' + ' L'.join('%s %s' % f.xy(p) for p in q) + ' Z' for q in ('HPRV', 'EJSZ'))
    return f"<path d='{d}' fill='{col}' fill-opacity='{op}' fill-rule='evenodd'/>"


V['б) Чему равен периметр экрана EJSZ?'] = f.uslovie(ramka('#8b9aab', .45))
s = ramka(GOLD, .4) + f.poly('EJSZ', BLUE, .25, .8) + f.met('H', 'P', '14', 'n', INK) + f.met('P', 'R', '20', 'p', INK)
s += f.txt((7, 11.5), 'S(EJSZ)', 0, 1.1, BLUE, 3.6)
V['S(рамки) = S(HPRV) − S(EJSZ) = 14 · 20 − S(EJSZ) = 150'] = f.risunok(
    s, f"{cv(GOLD, 'рамка')} — это HPRV без {cv(BLUE, 'экрана EJSZ')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp-O-10.vis.json'))
