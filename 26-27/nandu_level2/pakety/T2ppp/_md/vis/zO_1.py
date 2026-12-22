"""Рисунки условия T2ppp-O-1. Координаты — в кирпичах x, y вверх: деталь 2 × 5, прямоугольник ERSV 9 × 10."""
import os
from ris import *
V = {}
PT = {'E': (0, 0), 'R': (9, 0), 'S': (9, 10), 'V': (0, 10), 'J': (2, 0), 'N': (2, 10)}
SEG = ['ER', 'RS', 'SV', 'VE', 'JN', ((7, 0), (7, 10)), ((0, 5), (2, 5)), ((7, 5), (9, 5))]
SEG += [((2, j), (7, j)) for j in (2, 4, 6, 8)]
f = Ris(PT, SEG, U=7, mw=330)
pr = lambda x, y, w, h: [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
V['б) Чему равна площадь JRSN?'] = f.uslovie()
s = ''.join(f.poly(pr(0, y, 2, 5), GREEN, .25, .6) for y in (0, 5)) + ''.join(f.poly(pr(2, y, 5, 2), BLUE, .25, .6) for y in range(0, 10, 2))
s += f.line('J', 'N', INK, 1.5) + ''.join(f.zas(p, True, INK) for p in 'JN')
V['5 · короткая сторона = 2 · длинная сторона'] = f.risunok(
    s, f"Вдоль JN: {cv(BLUE, '5 коротких сторон')} = {cv(GREEN, '2 длинные стороны')}.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp-O-1.vis.json'))
