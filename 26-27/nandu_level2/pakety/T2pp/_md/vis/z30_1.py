"""Рисунки задачи T2pp-30-1. U = (0, 0), V = (20, 0), W = (2, 11); A: UA : AV = 1 : 3, C: AC : CV = 4 : 3, B: WB : BV = 3 : 2; y вверх."""
import os
from ris import *
PT = {'U': (0, 0), 'V': (20, 0), 'W': (2, 11), 'A': (5, 0), 'B': (12.8, 4.4), 'C': (5 + 60 / 7, 0)}
f = Ris(PT, ['UV', 'VW', 'WU', 'WA', 'AB', 'BC'], U=6, mw=480,
        off={'A': (0, 4.6), 'C': (0, 4.6), 'B': (2, -2.2), 'W': (0, -2.4)})
C = {'UAW': VIO, 'ABW': BLUE, 'ABC': RED, 'BCV': GREEN}
n = lambda t: cv(C[t], t)
p = lambda t, op=.42: f.poly(t, C[t], op)
def tsentr(t):
    return tuple(sum(PT[q][i] for q in t) / 3 for i in (0, 1))
def vnutri(t, s, dx=0, dy=1.1, size=3.4):
    return f.txt(tsentr(t), s, dx, dy, LAB, size)
def chasti(a, b, k, naruzhu=None):                                       # засечки: ab из k равных частей; naruzhu — номер засечки у основания высоты, она только снаружи
    (x1, y1), (x2, y2) = f.xy(a), f.xy(b)
    d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    ex, ey = -(y2 - y1) / d * 1.3, (x2 - x1) / d * 1.3
    e = ''
    for i in range(k + 1):
        X, Y = x1 + (x2 - x1) * i / k, y1 + (y2 - y1) * i / k
        m, w = (1.5, 0) if i == naruzhu else (1, 1)
        e += f"<line x1='{r2(X - m * ex)}' y1='{r2(Y - m * ey)}' x2='{r2(X + w * ex)}' y2='{r2(Y + w * ey)}' stroke='{LAB}' stroke-width='0.7' stroke-linecap='round'/>"
    return e
def osn(q, a, b):                                                        # основание перпендикуляра из q на прямую ab
    (x, y), (x1, y1), (x2, y2) = PT[q], PT[a], PT[b]
    t = ((x - x1) * (x2 - x1) + (y - y1) * (y2 - y1)) / ((x2 - x1) ** 2 + (y2 - y1) ** 2)
    return x1 + t * (x2 - x1), y1 + t * (y2 - y1)
def vysota(q, a, b):
    H = osn(q, a, b)
    return f.line(q, H, LAB, .7, True) + f.pryamoy(H, q, a, LAB)
HB = osn('B', 'U', 'V')

V = {}
V['в) Чему равна площадь треугольника UBW?'] = f.uslovie()
imena = lambda: vnutri('UAW', 'UAW', -.4, 1.1, 2.8) + ''.join(vnutri(t, t, size=2.8) for t in ('ABW', 'ABC')) + vnutri('BCV', 'BCV', -.6, 1.6, 2.6)
V['на четыре треугольника UAW, ABW, ABC и BCV.'] = f.risunok(''.join(p(t) for t in C) + imena())
V['ACBW состоит из ABC и ABW.'] = f.risunok(p('ABC') + p('ABW'), f"а) площадь ACBW: {n('ABC')} и {n('ABW')}")
V['UVW состоит из UAW, ABW, ABC и BCV.'] = f.risunok(
    ''.join(p(t) for t in C), f"б) площадь UVW: {n('UAW')}, {n('ABW')}, {n('ABC')} и {n('BCV')}")
UB = f.line('U', 'B', GOLD, 1.3)
s = f.poly('UBW', GOLD, .4) + f.poly('UBV', INK, .12, .6) + UB
V['UBW — часть UVW, и его площадь найдём из площади UVW.'] = f.risunok(
    s, f"в) площадь {cv(GOLD, 'UBW')}: отрезок UB проведён, вторая часть UVW — {cv(INK, 'UBV')}")
s = p('ABC') + ''.join(p(t, .25) for t in ('BCV', 'ABW', 'UAW'))
s += vnutri('ABC', '24') + vnutri('BCV', '? ①', -.6, 1.8, 2.8) + vnutri('ABW', '? ②') + vnutri('UAW', '? ③', -.4, 1.1, 3)
V['S(ABC) = 24 → S(BCV) → S(ABV) → S(ABW) → S(AVW) → S(UAW)'] = f.risunok(s, f"площадь {n('ABC')} известна. Перед шагом ② соберём ABV, перед шагом ③ — AVW.")
s = p('ABC') + p('BCV') + vysota('B', 'U', 'V') + f.txt((HB[0], 1.8), 'h', -3.4, 1, LAB)
V['из B перпендикуляр h к прямой UV'] = f.risunok(s, f"{n('ABC')} и {n('BCV')}: вершина B общая, высота h одна.")
s = p('ABC', .3) + p('BCV', .3) + f.line('A', 'C', RED, 1.4) + f.line('C', 'V', GREEN, 1.4) + chasti('A', 'V', 7)
s += f.met('A', 'C', '4 части', 'n', RED) + f.met('C', 'V', '3 части', 'n', GREEN)
V['AC = AV − CV = 7/7 · AV − 3/7 · AV = 4/7 · AV'] = f.risunok(s, f"в AV {cv(LAB, 'семь равных частей')}: в {cv(RED, 'AC')} четыре, в {cv(GREEN, 'CV')} три")
naklon = lambda t, s, col: f.txt(tuple(PT['W'][i] + t * (PT['V'][i] - PT['W'][i]) for i in (0, 1)), s, 4.6, -2.8, col)
s = p('ABW') + p('ABC') + p('BCV') + f.line('W', 'B', BLUE, 1.4) + f.line('B', 'V', LAB, 1.4) + chasti('W', 'V', 5, 2) + vysota('A', 'W', 'V')
s += naklon(.3, '3 части', BLUE) + naklon(.84, '2 части', LAB) + vnutri('ABC', '24') + vnutri('BCV', '18', -.6, 1.8, 2.8)
V['«2 · WB = 3 · BV» ⇒ WB : BV = 3 : 2.'] = f.risunok(
    s, f"{n('ABW')} и ABV = {n('ABC')} + {n('BCV')}: вершина A общая, высота из A одна.")
s = ''.join(p(t) for t in C) + f.line('U', 'A', VIO, 1.4) + f.line('A', 'V', LAB, 1.4) + chasti('U', 'V', 4) + vysota('W', 'U', 'V')
s += f.met('U', 'A', '1 часть', 'n', VIO) + f.met('A', 'V', '3 части', 'n', LAB, t=.36)
s += vnutri('ABW', '63') + vnutri('ABC', '24') + vnutri('BCV', '18', -.6, 1.8, 2.8)
V['«AV = 3 · UA» ⇒ UA : AV = 1 : 3.'] = f.risunok(
    s, f"{n('UAW')} и AVW = {n('ABW')} + {n('ABC')} + {n('BCV')}: вершина W общая, высота из W одна.")
s = f.poly('UVW', INK, .1, .8) + f.poly('UBW', GOLD, .4) + f.line('W', 'B', GOLD, 1.5) + f.line('B', 'V', LAB, 1.4) + chasti('W', 'V', 5, 1)
s += vysota('U', 'W', 'V') + naklon(.3, '3 части', GOLD) + naklon(.84, '2 части', LAB)
V['в WV 5 равных частей, в WB 3 такие же части.'] = f.risunok(
    s, f"{cv(GOLD, 'UBW')} и {cv(INK, 'UVW')}: вершина U общая, высота из U одна.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp-30-1.vis.json'))
