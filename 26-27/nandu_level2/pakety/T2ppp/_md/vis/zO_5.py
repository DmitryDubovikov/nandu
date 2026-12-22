"""Рисунки условия T2ppp-O-5. Координаты — в сторонах лоскута x, y вверх: одеяло BGTW 6 × 3."""
import os
from ris import *
V = {}
PT = {'B': (0, 0), 'G': (6, 0), 'W': (0, 3), 'E': (2, 0), 'F': (4, 0), 'T': (6, 3), 'L': (0, 1)}
SEG = ['BG', 'GT', 'TW', 'WB', 'EF', 'FT', 'TE', 'LE', 'EW']
f = Ris(PT, SEG, U=15, mw=460)
shvy = lambda col, w: ''.join(f.line((i, 0), (i, 3), col, w) for i in range(1, 6)) + ''.join(f.line((0, j), (6, j), col, w) for j in (1, 2))
V['б) Чему равен периметр одеяла BGTW?'] = f.uslovie(shvy('#8b9aab', .35))
s = f.poly('EFT', BLUE, .35, .8) + f.line('E', 'F', GOLD, 1.3) + f.met('E', 'F', '2x', 'n')
s += f.line('F', 'G', GREEN, .6, True) + f.line('T', 'G', GREEN, 1.3) + f.pryamoy('G', 'T', 'F', GREEN) + f.met('T', 'G', '3x', 'p', GREEN)
V['S(EFT) = EF · TG : 2 = 2x · 3x : 2 = 75'] = f.risunok(
    s, f"{cv(BLUE, 'EFT')}: основание {cv(GOLD, 'EF = 2x')}, высота {cv(GREEN, 'TG = 3x')}", fon=shvy(DIM, .3))
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp-O-5.vis.json'))
