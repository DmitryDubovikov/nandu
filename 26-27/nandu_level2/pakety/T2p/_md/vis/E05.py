"""Рисунки главы 5. Координаты — в см, A = (0, 0), y вверх. Пример 1: x = 5, h = 22. Пример 2: x = 4, w = 10."""
import os
from ris import *
V = {}

# ---------- пример 1
PT = {'A': (0, 0), 'B': (25, 0), 'C': (25, 22), 'D': (0, 22), 'E': (9, 34), 'F': (40, 0)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'DE', 'CE', 'BD', 'CF', 'BF'], U=1.9, mw=400, off={'C': (3.2, -0.6)})
V['б) Чему равна площадь AFCED?'] = f.uslovie(mw=380)
xm = f.line('A', (5, 0), GOLD, 1.6) + f.txt((2.5, 0), 'x', 0, 4.4)
def nakl(col=GOLD, q='both'):
    return f.txt((4.5, 28), '3x', -3.4, -0.6, col) + f.txt((17, 28), '4x', 3.4, -0.6, col)
ug = f.pryamoy('E', 'D', 'C')
s = xm + f.razmer('A', 'B', '5x', 8) + f.met('B', 'F', '3x', 'n') + f.met('D', 'C', '5x', 'n') + nakl()
s += f.met('A', 'D', 'h', 'l', VIO) + f.met('B', 'C', 'h', 'p', VIO) + ug
V['CD = 5x, CE = 4x, DE = BF = 3x, BC = h.'] = f.risunok(s, f"{cv(GOLD, 'x')} = CD : 5, {cv(VIO, 'h')} = BC", niz=6)
s = f.poly('BCD', BLUE, .4) + f.poly('CDE', GREEN, .4) + f.line('C', 'D', INK, 1.5) + ug + f.pryamoy('C', 'B', 'D')
s += f.met('D', 'C', '5x', 'n', INK, t=.62) + f.met('B', 'C', 'h', 'p', BLUE, t=.4) + nakl(GREEN) + xm
V['CE перпендикулярна DE ⇒ катеты CDE: CE = 4x и DE = 3x.'] = f.risunok(s, f"а) площадь BCED: {cv(BLUE, 'BCD')} и {cv(GREEN, 'CDE')}")
s = f.poly('AFCD', RED, .3) + f.poly('CDE', GREEN, .4) + f.line('C', 'D', INK, 1.5) + ug
s += f.razmer('A', 'F', '8x', 8, RED) + f.met('D', 'C', '5x', 'n', RED, t=.62) + f.met('A', 'D', 'h', 'l', RED) + nakl(GREEN) + xm
V['с основаниями AF = 5x + 3x = 8x и CD = 5x и высотой AD = h.'] = f.risunok(s, f"б) площадь AFCED: {cv(RED, 'AFCD')} и {cv(GREEN, 'CDE')}", niz=6)

# ---------- пример 2
PT = {'A': (0, 0), 'B': (16, 0), 'C': (16, 12), 'D': (0, 12), 'E': (26, 12), 'F': (26, 22), 'G': (16, 22)}
g = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'CE', 'EF', 'FG', 'GC', 'AE', 'EG', 'AG'], U=3, mw=400, off={'C': (2.8, 4)})
V['б) Чему равна площадь ABCEG?'] = g.uslovie(mw=380)
xm = g.line('A', (4, 0), GOLD, 1.6) + g.txt((2, 0), 'x', 0, 4.4)
s = xm + g.razmer('A', 'B', '4x', 8) + g.met('A', 'D', '3x', 'l') + g.met('B', 'C', '3x', 'p', t=.3) + g.met('D', 'C', '4x', 'v', t=.25)
s += g.met('C', 'E', 'w', 'n', VIO, t=.4) + g.met('C', 'G', 'w', 'l', VIO, t=.35) + g.met('E', 'F', 'w', 'p', VIO) + g.met('G', 'F', 'w', 'v', VIO)
V['AB = CD = 4x, BC = AD = 3x, CE = CG = w.'] = g.risunok(s, f"{cv(GOLD, 'x')} = BC : 3, {cv(VIO, 'w')} — сторона квадрата CEFG", niz=6)
tri = g.poly('CEG', BLUE, .4) + g.poly('ACE', GREEN, .4) + g.poly('ACG', RED, .35)
# На продолжении AC координаты пропорциональны 16 и 12. На EG их сумма равна 38.
P = (16 * 38 / 28, 12 * 38 / 28)
s = xm + g.poly('AEG', VIO, .2) + ''.join(g.line('C', q, INK, 1.1) for q in 'AEG')
s += g.line('C', P, GOLD, .9, True) + g.txt(P, 'P', 2.6, -1.6, GOLD, 3.4)
V['C лежит внутри AEG.'] = g.risunok(s, f"Продолжим AC до встречи с EG в точке {cv(GOLD, 'P')}.")
s = tri + ''.join(g.line('C', q, INK, 1.1) for q in 'AEG')
s += g.line('A', 'D', GREEN, 1, True) + g.line('D', 'C', GREEN, .7, True) + g.met('A', 'D', '3x', 'l', GREEN) + g.pryamoy('D', 'A', 'C', GREEN)
s += g.line('A', 'B', RED, 1, True) + g.line('B', 'C', RED, .7, True) + g.razmer('A', 'B', '4x', 8, RED) + g.pryamoy('B', 'A', 'C', RED)
s += g.met('C', 'E', 'w', 'n', INK, t=.4) + g.met('C', 'G', 'w', 'l', INK, t=.35) + xm
V['высота ACG к основанию CG равна AB = 4x.'] = g.risunok(s, f"а) площадь AEG: {cv(BLUE, 'CEG')}, {cv(GREEN, 'ACE')} с высотой AD и {cv(RED, 'ACG')} с высотой AB", niz=6)
s = g.poly('ABG', VIO, .35) + g.poly('CEG', BLUE, .4) + g.line('C', 'G', INK, 1.5) + g.pryamoy('B', 'A', 'C') + g.pryamoy('C', 'E', 'G')
s += g.razmer('A', 'B', '4x', 8, VIO) + g.met('B', 'C', '3x', 'p', VIO, t=.3) + g.met('C', 'G', 'w', 'l', INK, t=.35) + g.met('C', 'E', 'w', 'n', BLUE, t=.4) + xm
V['катеты ABG: AB = 4x и BG = 3x + w.'] = g.risunok(s, f"б) площадь ABCEG: {cv(VIO, 'ABG')} и {cv(BLUE, 'CEG')}", niz=6)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p_glava_05.vis.json'))
