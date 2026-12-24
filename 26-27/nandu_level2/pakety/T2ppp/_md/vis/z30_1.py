"""Рисунки задачи T2ppp-30-1. Координаты — в кирпичах x, y вверх: слева два больших 3 × 3, правее три средних 2 × 2,
у среднего из них справа два малых 1 × 1. FN и UK — общие отрезки."""
import os
from ris import *
V = {}
pr = lambda x0, y0, a: [(x0, y0), (x0 + a, y0), (x0 + a, y0 + a), (x0, y0 + a)]
BOL, SRED, MAL = [pr(0, i, 3) for i in (0, 3)], [pr(3, i, 2) for i in (0, 2, 4)], [pr(5, i, 1) for i in (2, 3)]
PT = {'N': (3, 0), 'F': (3, 6), 'T': (3, 4), 'U': (5, 4), 'K': (5, 2), 'W': (6, 4), 'E': (6, 3), '0': (0, 0)}
SEG = [(d[i], d[(i + 1) % 4]) for d in BOL + SRED + MAL for i in range(4)] + ['NE', 'TE']
f = Ris(PT, SEG, U=11, mw=360, off={'N': (0, 4.6), 'F': (0, -2.2), 'T': (-2.8, -1.2), 'U': (2.6, -2), 'K': (2.8, 4.2),
                                    'W': (3.2, -1), 'E': (3.4, 1.2)})
del f.PT['0']      # точка нужна была только для границ чертежа
V['б) Чему равна площадь треугольника NTE?'] = f.uslovie()

cvet = lambda op, w=.6: ''.join(f.poly(d, c, op, w) for D, c in ((BOL, BLUE), (SRED, GREEN), (MAL, VIO)) for d in D)
s = cvet(.2) + f.line('F', 'N', INK, 1.5) + f.line('U', 'K', INK, 1.5)
s += ''.join(f.zas(p, True, INK) for p in 'FNUK')
V['сторона среднего = 2 · сторона малого'] = f.risunok(
    s, f"Вдоль FN: {cv(BLUE, 'две стороны больших')} = {cv(GREEN, 'три стороны средних')}.<br>"
       f"Вдоль UK: {cv(GREEN, 'одна сторона среднего')} = {cv(VIO, 'две стороны малых')}.")
xm = f.line('U', 'W', GOLD, 1.6) + f.txt((5.62, 4), 'x', 0, -1.8)
s = xm + f.line('T', 'U', GOLD, 1) + f.met('T', 'U', '2x', 'v') + f.line((0, 0), (3, 0), GOLD, 1) + f.met((0, 0), (3, 0), '3x', 'n')
V['UW = x, TU = 2x, сторона большого квадрата 3x.'] = f.risunok(s, f"{cv(GOLD, 'x')} = сторона малого квадрата.")
D = BOL[0]
s = f.poly(D, BLUE, .3) + f.met((0, 0), (3, 0), '3x', 'n', BLUE) + f.met((0, 3), (3, 3), '3x', 'v', BLUE)
s += f.met((0, 0), (0, 3), '3x', 'l', BLUE) + f.txt((3, 1.5), '3x', -3.4, 1.1, BLUE) + xm
V['у большого квадрата четыре стороны по 3x.'] = f.risunok(s, f"а) периметр {cv(BLUE, 'большого квадрата')}")
s = f.poly('NTE', GREEN, .35) + f.line('N', 'T', GREEN, 1.5) + f.txt((3, 1.5), '4x', -3.2, 1.1, GREEN)
s += f.line('T', 'W', RED, 1.4) + f.line('W', 'E', INK, 1) + f.txt((4.2, 4), '3x', 0, -1.8, RED) + f.pryamoy('T', 'N', 'U', RED)
s += f.pryamoy('W', 'E', 'T', RED)
s += f.line('E', (3, 3), RED, .8, True) + f.pryamoy((3, 3), 'N', 'E', RED)
V['TW = TU + UW = 2x + x = 3x'] = f.risunok(s, f"б) площадь {cv(GREEN, 'NTE')}: основание {cv(GREEN, 'NT')}, высота из E показана пунктиром и равна {cv(RED, 'TW')}")
kr = lambda c, *o: ''.join(f.line(a, b, c, 1.5) for a, b in o)
s = kr(BLUE, ((0, 0), (0, 6)), ((0, 0), (3, 0)), ((0, 6), (3, 6))) + kr(GREEN, ((3, 0), (5, 0)), ((3, 6), (5, 6)), ((5, 0), (5, 2)), ((5, 4), (5, 6)))
s += kr(VIO, ((5, 2), (6, 2)), ((5, 4), (6, 4)), ((6, 2), (6, 4)))
s += f.zas((0, 3), True, BLUE) + f.zas((6, 3), True, VIO, h=1)
s += f.met((0, 0), (0, 3), '3x', 'l', BLUE) + f.met((0, 3), (0, 6), '3x', 'l', BLUE) + f.met((0, 0), (3, 0), '3x', 'n', BLUE) + f.met((0, 6), (3, 6), '3x', 'v', BLUE)
s += f.met((3, 0), (5, 0), '2x', 'n', GREEN) + f.met((3, 6), (5, 6), '2x', 'v', GREEN) + f.met((5, 0), (5, 2), '2x', 'p', GREEN, t=.4) + f.met((5, 4), (5, 6), '2x', 'p', GREEN, t=.6)
s += f.txt((5.62, 4), 'x', 0, -1.8, VIO) + f.txt((5.6, 2), 'x', 0, 4, VIO) + f.met((6, 2), (6, 3), 'x', 'p', VIO) + f.met((6, 3), (6, 4), 'x', 'p', VIO)
V['на краю фигуры лежат четыре стороны больших квадратов, четыре стороны средних и четыре стороны малых.'] = f.risunok(
    s, f"На краю: {cv(BLUE, '4 · 3x')}, {cv(GREEN, '4 · 2x')}, {cv(VIO, '4 · x')}.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp-30-1.vis.json'))
