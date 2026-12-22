"""Рисунки условия T2ppp-O-6. Координаты — в сантиметрах, y вверх: плитка 15 × 10, внизу 5 × 2 плитки, над ними 2 × 3."""
import os
from ris import *
V = {}
PT = {'D': (15, 0), 'E': (60, 0), 'G': (75, 20), 'H': (45, 20), 'T': (15, 50), 'N': (15, 20), 'Z': (0, 20)}
KOR = ['DE', 'EG', 'GH', 'HT', 'TN', 'NZ', 'ZD']
f = Ris(PT, KOR, U=1.35, mw=440, off={'N': (-3, -1.6), 'T': (-3.2, -1.2), 'H': (3, -1.6)})
PL = [((0, y), (75, y)) for y in (0, 10, 20)] + [((i * 15, 0), (i * 15, 20)) for i in range(6)]
PL += [((15, y), (45, y)) for y in (30, 40, 50)] + [((i * 15, 20), (i * 15, 50)) for i in (1, 2, 3)]
plitki = lambda col, w: ''.join(f.line(a, b, col, w) for a, b in PL)
bort = ''.join(f.line(q[0], q[1], INK, 1.0) for q in KOR)
V['б) Чему равен периметр всей фигуры из шестнадцати стёкол?'] = f.uslovie(plitki('#8b9aab', .35) + bort)
s = f.poly('DEGZ', BLUE, .35, .8) + f.poly('NHT', GREEN, .35, .8) + f.line('N', 'H', GOLD, 1.4)
V['S(DEGHTNZ) = S(DEGZ) + S(NHT)'] = f.risunok(
    s, f"{cv(GOLD, 'NH')} режет кораблик на {cv(BLUE, 'трапецию')} и {cv(GREEN, 'треугольник')}", fon=plitki(DIM, .3))
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp-O-6.vis.json'))
