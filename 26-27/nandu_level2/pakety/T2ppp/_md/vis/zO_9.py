"""Рисунки условия T2ppp-O-9. Координаты — в метрах, y вверх: сцена FNTV 20 × 6, щит 5 × 2, помост ERNF высотой 4."""
import os
from ris import *
V = {}
PT = {'E': (2, -4), 'R': (18, -4), 'N': (20, 0), 'T': (20, 6), 'V': (0, 6), 'F': (0, 0)}
SEG = ['FN', 'NT', 'TV', 'VF', 'FE', 'ER', 'RN']
f = Ris(PT, SEG, U=5, mw=440, off={'F': (-3.2, 1.2), 'N': (3.4, 1.2), 'E': (-1.5, 4.6), 'R': (1.5, 4.6)})
shity = lambda col, w: ''.join(f.line((x, 0), (x, 6), col, w) for x in (5, 10, 15)) + ''.join(f.line((0, y), (20, y), col, w) for y in (2, 4))
V['б) Чему равна площадь треугольника VTE?'] = f.uslovie(shity('#8b9aab', .35))
s = f.poly('FNTV', BLUE, .25, .7) + f.poly('ERNF', GREEN, .3, .7) + f.line('E', (2, 0), GOLD, 1.1) + f.pryamoy((2, 0), 'E', 'N', GOLD)
s += f.txt((2, -2), 'h', 2.6, 1.1) + f.met('E', 'R', '16', 'n', GREEN) + f.met('N', 'T', '6', 'p', BLUE) + f.met('F', 'N', '20', 'n', INK)
V['S(ERNF) = (20 + 16) : 2 · h = 3/5 · (20 · 6)'] = f.risunok(
    s, f"{cv(GREEN, 'площадь помоста')} = 3/5 {cv(BLUE, 'площади сцены')}", fon=shity(DIM, .3))
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp-O-9.vis.json'))
