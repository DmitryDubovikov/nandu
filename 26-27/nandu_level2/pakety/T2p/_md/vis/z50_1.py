"""Рисунки задачи T2p-50-1. Координаты — в кирпичах x: AE = 2, EB = 3, AD = 6, BC = 8; A = (0, 0), y вверх; EF : FC = 2 : 3."""
import os
from ris import *
TEAL, PINK, SER = '#4fd0d6', '#e88ac4', '#9db2c6'                        # CDE, BEF, трапеция ABCD
PT = {'A': (0, 0), 'B': (5, 0), 'C': (5, 8), 'D': (0, 6), 'E': (2, 0), 'F': (3.2, 3.2)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'DE', 'CE', 'BF', 'DF'], U=10, mw=300, off={'F': (3.4, 1.2)})
V = {}
V['в) Чему равна площадь ABFD?'] = f.uslovie(mw=280)

xm = f.line('A', (1, 0), GOLD, 1.6) + f.txt((0.5, 0), 'x', 0, -1.8)      # исходное место x — у A
ae = lambda c=GOLD: f.met('A', 'E', '2x', 'n', c)
eb = lambda c=GOLD: f.met('E', 'B', '3x', 'n', c)
ad = lambda c=GOLD: f.met('A', 'D', '6x', 'l', c)
bc = lambda s, c=GOLD: f.met('B', 'C', s, 'p', c)

s = f.line('B', 'C', LAB, 1.1) + bc('?', LAB) + xm + ae() + eb() + ad()
V['AE = 2x, EB = 3x, AD = 6x, а BC'] = f.risunok(s, f"{cv(GOLD, 'x')} = AE : 2")
V['BC — сторона треугольника BCE, а площадь BCE сравнили с площадью ADE.'] = f.risunok(f.poly('BCE', RED, .2, .5) + f.poly('ADE', GREEN, .2, .5) + f.line('B', 'C', LAB, 1.3) + xm, f"а) длина {cv(LAB, 'BC')}")
V['делит треугольник BCE на BCF и BEF.'] = f.risunok(f.poly('BCF', BLUE, .45) + xm, f"б) площадь {cv(BLUE, 'BCF')}")
s = f.poly('ADE', GREEN, .4) + f.poly('DEF', VIO, .45) + f.poly('BEF', PINK, .4) + xm
V['режут ABFD на треугольники ADE, DEF и BEF.'] = f.risunok(s, f"в) площадь ABFD: {cv(GREEN, 'ADE')}, {cv(VIO, 'DEF')} и {cv(PINK, 'BEF')}")

s = f.poly('ADE', GREEN, .4) + f.poly('BCE', RED, .35) + xm + ae(GREEN) + ad(GREEN) + eb(RED) + bc('BC', RED)
s += f.pryamoy('A', 'E', 'D') + f.pryamoy('B', 'E', 'C')
V['у BCE катеты EB = 3x и BC, у ADE катеты AE = 2x и AD = 6x.'] = f.risunok(s, f"{cv(RED, 'BCE')} вдвое больше, чем {cv(GREEN, 'ADE')}")
s = f.poly('ABCD', SER, .3) + xm + ad(SER) + bc('8x', SER) + f.razmer('A', 'B', '5x', 7, SER)
V['с основаниями AD = 6x и BC = 8x и высотой AB = 2x + 3x = 5x.'] = f.risunok(s, f"трапеция {cv(SER, 'ABCD')}", niz=4)

def chasti():                                                            # CE из 5 равных частей
    e = ''
    for i in range(6):
        X, Y = f.xy((2 + .6 * i, 1.6 * i)); d = 1.3 / 73 ** .5
        e += f"<line x1='{r2(X - 8 * d)}' y1='{r2(Y - 3 * d)}' x2='{r2(X + 8 * d)}' y2='{r2(Y + 3 * d)}' stroke='{LAB}' stroke-width='0.8' stroke-linecap='round'/>"
    return e
def noga(p):                                                             # основание перпендикуляра из p на прямую CE
    t = (3 * (p[0] - 2) + 8 * p[1]) / 73
    return (2 + 3 * t, 8 * t)
def vys(p, dx, dy):
    n = noga(PT[p]); m = ((PT[p][0] + n[0]) / 2, (PT[p][1] + n[1]) / 2)
    return f.line(p, n, LAB, .7, True) + f.pryamoy(n, p, 'C', LAB) + f.txt(m, 'h', dx, dy, LAB)
s = f.poly('BCE', RED, .16) + f.poly('BCF', BLUE, .45) + chasti() + vys('B', -.6, 3.6) + xm
V['h — высота и в BCF, и в BCE.'] = f.risunok(s, f"{cv(BLUE, 'BCF')} — кусок {cv(RED, 'BCE')}; в CE {cv(LAB, '5 равных частей')}, в FC 3")
s = f.poly('BCE', RED, .35) + xm + eb(RED) + bc('8x', RED)
V['Катеты EB = 3x и BC = 8x.'] = f.risunok(s, f"площадь {cv(RED, 'BCE')}")
s = f.poly('CDE', TEAL, .16) + f.poly('DEF', VIO, .45) + chasti()
n = noga(PT['D']); s += f.line('D', n, LAB, .7, True) + f.pryamoy(n, 'D', 'C', LAB) + xm
V['EF и CE лежат на одной прямой ⇒ высота из D у них одна.'] = f.risunok(s, f"{cv(VIO, 'DEF')} — кусок {cv(TEAL, 'CDE')}; в CE {cv(LAB, '5 равных частей')}, в EF 2")
s = f.poly('CDE', TEAL, .35) + f.poly('ADE', GREEN, .25) + f.poly('BCE', RED, .22) + xm
s += f.txt((.62, 1.6), '150', 0, 0, GREEN) + f.txt((4.38, 4.4), '300', 0, 0, RED)
V['это трапеция ABCD без треугольников ADE и BCE.'] = f.risunok(s, f"{cv(TEAL, 'CDE')} = ABCD без {cv(GREEN, 'ADE')} и {cv(RED, 'BCE')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p-50-1.vis.json'))
