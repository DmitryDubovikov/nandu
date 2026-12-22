"""Рисунки задачи T2p-70-3. Координаты — в кирпичах x: AB = 20, BC = 15, CE = 9; A = (0, 0), y вверх; G на 13x правее прямой BE."""
import os
from ris import *
TEAL, LIME, PINK = '#4fd0d6', '#b7dd5a', '#f08cc0'
PT = {'A': (0, 0), 'B': (20, 0), 'C': (20, 15), 'D': (0, 15), 'E': (20, 24), 'F': (0, 24), 'G': (33, 27), 'K': (16, 15)}
SEG = ['AB', 'BE', 'EF', 'FA', 'DC', 'AK', 'KF', 'KE', 'KB', 'AC', 'BG', 'CG', 'EG']
f = Ris(PT, SEG, U=3.2, mw=420, off={'C': (3, 3.6), 'E': (-2.6, -1.8), 'G': (3, 0), 'K': (-0.7, 6), 'D': (-3.2, 1.2)})
V = {}
V['в) Чему равна площадь ABGC?'] = f.uslovie(mw=400)
xm = f.line('A', (1, 0), GOLD, 1.6) + f.txt((0.5, 0), 'x', 0.8, 4.4)      # место x — у A

s = xm + f.met('A', 'B', '20x', 'n') + f.met('B', 'C', '15x', 'p', t=.55) + f.met('A', 'D', '15x', 'l')
s += f.met('D', 'K', '16x', 'v', t=.4) + f.met('K', 'C', '4x', 'v') + f.met('F', 'E', '20x', 'v')
V['AB = 20x, BC = 15x, DK = 16x, KC = 4x.'] = f.risunok(s, f"{cv(GOLD, 'x')} = AB : 20")

s = f.poly('ABEF', VIO, .15, 1.2) + f.met('A', 'B', '20x', 'n', VIO) + f.met('A', 'D', '15x', 'l', VIO) + f.met('D', 'F', 'DF', 'l', VIO) + xm
V['со сторонами AB = 20x и AF = 15x + DF.'] = f.risunok(s, f"а) периметр {cv(VIO, 'ABEF')}")

s = f.poly('AKB', GREEN, .35) + f.line('A', 'B', GREEN, 1.4) + f.line('A', 'D', RED, 1.3) + f.pryamoy('A', 'D', 'B')
s += f.line('K', (16, 0), RED, 1, True) + f.pryamoy((16, 0), 'K', 'A') + f.met('A', 'D', '15x', 'l', RED) + f.met('A', 'B', '20x', 'n', GREEN) + xm
K0, f.off['K'] = f.off['K'], (0.1, -2.6)                                  # под K идёт пунктир высоты — буква сверху
V['высота из K равна AD = 15x.'] = f.risunok(s, f"б) площадь {cv(GREEN, 'AKB')}: основание AB, {cv(RED, 'высота')} равна AD")
f.off['K'] = K0

s = f.poly('ABC', PINK, .35) + f.poly('BCG', BLUE, .4) + f.met('A', 'B', '20x', 'n', PINK) + f.met('B', 'C', '15x', 'p', LAB, t=.55) + xm
V['катеты ABC равны AB = 20x и BC = 15x.'] = f.risunok(s, f"в) площадь ABGC: {cv(PINK, 'ABC')} и {cv(BLUE, 'BCG')}")

s = f.poly('FKE', LIME, .3) + f.poly('AKC', TEAL, .4)
s += f.line('K', (16, 24), RED, 1, True) + f.pryamoy((16, 24), 'K', 'F') + f.line('D', 'F', RED, 1.2) + f.met('D', 'F', 'DF', 'l', RED)
s += f.line('D', 'K', TEAL, .8, True) + f.line('A', 'D', RED, 1.2) + f.pryamoy('D', 'A', 'K') + f.met('A', 'D', '15x', 'l', RED)
s += f.met('F', 'E', '20x', 'v', LIME) + f.met('K', 'C', '4x', 'v', TEAL) + xm
V['20x · DF : 2 = 3 · (4x · 15x : 2)'] = f.risunok(s, f"{cv(LIME, 'FKE')} и {cv(TEAL, 'AKC')}; {cv(RED, 'высоты')} равны DF и AD")

H = (20, 27)
OR = '#f58a4b'                                                            # CEG: красный занят высотами
s = f.poly('BCG', BLUE, .4) + f.poly('CEG', OR, .35) + f.line('E', H, LAB, .7, True) + f.line(H, 'G', LAB, .8, True) + f.pryamoy(H, 'G', 'E', LAB)
s += f.txt((26.5, 27), 'h', 0, -1.6, LAB) + f.met('B', 'C', '15x', 'p', LAB, t=.55) + f.met('C', 'E', '9x', 'l', OR, t=.3) + xm
V['S(BCG) : S(CEG) = BC : CE = 15x : 9x = 5 : 3'] = f.risunok(s, f"у {cv(BLUE, 'BCG')} и {cv(OR, 'CEG')} одна высота {cv(LAB, 'h')}")

s = f.poly('ABEF', VIO, .25) + f.poly('BCG', BLUE, .4) + f.poly('CEG', OR, .35) + f.met('A', 'B', '20x', 'n', VIO) + f.met('A', 'F', '24x', 'l', VIO, t=.3)
s += f.txt((24, 13.5), '390', 0, 0, BLUE) + f.txt((24.3, 21.4), '234', 0, 0, OR) + xm
V['ABGEF состоит из прямоугольника ABEF и треугольников BCG и CEG.'] = f.risunok(s, f"вся фигура: {cv(VIO, 'ABEF')}, {cv(BLUE, 'BCG')} и {cv(OR, 'CEG')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p-70-3.vis.json'))
