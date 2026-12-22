"""Рисунки главы 10. Координаты — в кирпичах x: AB = 8, BC = 7; A = (0, 0), y вверх; F делит AE как 3 : 2."""
import os
from ris import *
TEAL = '#4fd0d6'                                                         # шестая фигура, ADE
PT = {'A': (0, 0), 'B': (8, 0), 'C': (8, 7), 'D': (0, 7), 'E': (8, 3), 'F': (4.8, 1.8)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'AE', 'BF', 'DF'], U=7, mw=400, off={'F': (0.6, -2.6)})
V = {}
V['б) Чему равна площадь BCDF?'] = f.uslovie(mw=360)

xm = f.line('C', (8, 6), GOLD, 1.6) + f.txt((8, 6.5), 'x', 3, 1.1)       # исходное место x — у C
def noga(p):                                                             # основание перпендикуляра из p на AE
    t = (8 * p[0] + 3 * p[1]) / 73
    return (8 * t, 3 * t)
HB, HD = noga(PT['B']), noga(PT['D'])

s = xm + f.met('A', 'B', '8x', 'n') + f.met('A', 'D', '7x', 'l') + f.met('B', 'E', '3x', 'p') + f.met('E', 'C', '4x', 'p')
V['x = EC : 4, AB = 8x, BC = 7x.'] = f.risunok(s, f"{cv(GOLD, 'x')} = EC : 4")
s = f.poly('ABE', RED, .12) + f.poly('ABF', BLUE, .45) + f.met('A', 'B', '8x', 'n', RED) + f.met('B', 'E', '3x', 'p', RED) + xm
V['угол B — угол прямоугольника ABCD.'] = f.risunok(s, f"а) площадь {cv(BLUE, 'ABF')}, часть {cv(RED, 'ABE')}")
s = f.poly('BCDF', VIO, .4) + f.poly('ABF', BLUE, .3) + f.poly('ADF', GREEN, .3) + xm
V['это прямоугольник ABCD без треугольников ABF и ADF.'] = f.risunok(s, f"б) площадь {cv(VIO, 'BCDF')}: ABCD без {cv(BLUE, 'ABF')} и {cv(GREEN, 'ADF')}")

# врезка: пример на числах, не из задачи
V['основания 4 и 6, высота 5.'] = figure(
    "<svg viewBox='0 0 82 48' role='img' aria-label='Два треугольника с одной высотой' style='max-width:380px'>"
    f"<polygon points='4,39 32,39 53,4' fill='{BLUE}' fill-opacity='0.4' stroke='{BLUE}' stroke-width='0.8' stroke-linejoin='round'/>"
    f"<polygon points='32,39 74,39 53,4' fill='{GREEN}' fill-opacity='0.4' stroke='{GREEN}' stroke-width='0.8' stroke-linejoin='round'/>"
    f"<line x1='53' y1='4' x2='53' y2='39' stroke='{LAB}' stroke-width='0.7' stroke-dasharray='1.4 1.1'/>"
    + ''.join(f"<text x='{x}' y='{y}' fill='{c}' font-size='3' text-anchor='middle' font-weight='600'>{t}</text>" for x, y, c, t in
              [(58, 27, LAB, 'h = 5'), (18, 43.4, BLUE, '4'), (53, 43.4, GREEN, '6'), (28, 32, BLUE, '10'), (46, 32, GREEN, '15')])
    + '</svg>', '4 · 5 : 2 = 10, 6 · 5 : 2 = 15; основания относятся как 4 : 6, и площади как 10 : 15, то есть как 2 : 3.')

def chasti():                                                            # AE из 5 равных частей
    e = ''
    for i in range(6):
        X, Y = f.xy((1.6 * i, .6 * i)); d = 1.3 / 73 ** .5
        e += f"<line x1='{r2(X - 3 * d)}' y1='{r2(Y - 8 * d)}' x2='{r2(X + 3 * d)}' y2='{r2(Y + 8 * d)}' stroke='{LAB}' stroke-width='0.8' stroke-linecap='round'/>"
    return e
def vys(p, n, dx, dy):
    m = ((PT[p][0] + n[0]) / 2, (PT[p][1] + n[1]) / 2)
    return f.line(p, n, LAB, .7, True) + f.pryamoy(n, p, 'A', LAB) + (f.txt(m, 'h', dx, dy, LAB) if dx else '')
s = f.poly('ABE', RED, .16) + f.poly('ABF', BLUE, .45) + chasti() + vys('B', HB, -2.4, 1.2) + xm
V['в AE 3 + 2 = 5 равных частей, в AF 3 такие же части.'] = f.risunok(s, f"{cv(BLUE, 'ABF')} — часть {cv(RED, 'ABE')}; в AE {cv(LAB, '5 равных частей')}, в AF 3.")
s = f.poly('ADE', TEAL, .16) + f.poly('ADF', GREEN, .4) + chasti() + vys('D', HD, 0, 0) + xm
V['AF и AE лежат на одной прямой ⇒ высота из D у них одна.'] = f.risunok(s, f"{cv(GREEN, 'ADF')} — часть {cv(TEAL, 'ADE')}; пунктир: высота из D на прямую AE.")
s = f.poly('ADE', TEAL, .3) + f.met('A', 'D', '7x', 'l', TEAL) + f.line('E', (0, 3), LAB, .7, True) + f.pryamoy((0, 3), 'E', 'D', LAB)
s += f.txt((4.9, 3), '8x', 0, -1.5, LAB) + xm
V['высота из E на AD равна AB = 8x.'] = f.risunok(s, f"площадь {cv(TEAL, 'ADE')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p_glava_10.vis.json'))
