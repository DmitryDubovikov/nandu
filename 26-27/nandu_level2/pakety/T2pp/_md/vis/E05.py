"""Рисунки главы 5. Координаты — в кирпичах x = TL; y вверх."""
import os
from ris import *
V = {}
# KLM синий, KTPQ зелёный, KMTPQ фиолетовый, TLM красный
PT = {'K': (0, 0), 'L': (4, 0), 'M': (4, 6), 'T': (3, 0), 'P': (3, -2), 'Q': (0, -2)}
f = Ris(PT, ['KL', 'LM', 'KM', 'MT', 'TP', 'PQ', 'QK'], U=10, mw=330, pole=12,
        off={'K': (-3.2, -1), 'L': (3.2, 2.6), 'T': (2.9, 4.2)})
V['б) Чему равна площадь KMTPQ?'] = f.uslovie(mw=300)
xm = f.line('T', 'L', GOLD, 1.6) + f.met('T', 'L', 'x', 'v')
xn = f.line('T', 'L', GOLD, 1.6) + f.txt((3.5, 0), 'x', 1.6, 4.4)      # x под отрезком TL
KT = lambda col: f.met('K', 'T', '3x', 'v', col, t=.62)
s = xm + f.line('K', 'T', BLUE) + KT(BLUE) + f.line('L', 'M', BLUE) + f.met('L', 'M', '6x', 'p', BLUE)
s += f.line('T', 'P', RED, 1.1, True) + f.met('T', 'P', '?', 'l', RED)
V['KT = 3x, TL = x, LM = 6x, а TP — неизвестный отрезок.'] = f.risunok(s, f"{cv(GOLD, 'x')} = TL; длина {cv(RED, 'TP')} неизвестна.")
s = f.poly('KLM', BLUE) + f.pryamoy('L', 'K', 'M', BLUE) + f.met('L', 'M', '6x', 'p', BLUE) + f.razmer('K', 'L', '4x', 28, BLUE)
s += f.line('L', (4, -2.9), BLUE, .4, True)      # выноска от L вниз, под прямоугольник KTPQ
V['KLM — прямоугольный треугольник с катетами KL = 4x и LM = 6x.'] = f.risunok(s, f"а) площадь {cv(BLUE, 'KLM')}", niz=6)
s = f.poly('KMTPQ', VIO) + f.poly('TLM', RED, .2, .6) + xn
V['KMTPQ — это шестиугольник KMLTPQ без треугольника TLM.'] = f.risunok(s, f"б) площадь {cv(VIO, 'KMTPQ')}: шестиугольник без {cv(RED, 'TLM')}")
s = f.poly('KLM', BLUE) + f.poly('KTPQ', GREEN, .45) + f.txt((1.5, -1), 'кусок', 0, 1.2, GREEN) + f.txt((2.1, 1.1), 'остаток', 0, 0, BLUE) + xn
V['это шестиугольник без одного KTPQ, то есть 3 − 1 = 2 площади KTPQ.'] = f.risunok(s, f"{cv(BLUE, 'остаток KLM')} — две площади {cv(GREEN, 'куска KTPQ')}")
s = f.poly('KTPQ', GREEN, .4) + KT(GREEN) + f.met('T', 'P', '2x', 'p', GREEN)
V['две стороны KT = 3x и две стороны TP = 2x.'] = f.risunok(s + xm, f"периметр {cv(GREEN, 'KTPQ')}")
s = f.poly('TLM', RED, .4) + f.met('L', 'M', '6x', 'p', RED) + xn + f.pryamoy('L', 'K', 'M', LAB)
V['угол TLM прямой, катеты TL = x и LM = 6x.'] = f.risunok(s, f"треугольник {cv(RED, 'TLM')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp_glava_05.vis.json'))
