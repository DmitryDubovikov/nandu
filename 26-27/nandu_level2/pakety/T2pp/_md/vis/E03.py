"""Рисунки главы 3. Q = (0, 0), R = (18, 0), H = (11, 12), W делит QR как 1 : 2, U делит HR как 2 : 3; y вверх.
Отрезка UW на чертеже условия нет: в рисунках решения он фиолетовый сплошной, высоты — белый пунктир."""
import os
from ris import *
PT = {'H': (11, 12), 'Q': (0, 0), 'R': (18, 0), 'W': (6, 0), 'U': (13.8, 7.2)}
f = Ris(PT, ['HQ', 'QR', 'RH', 'HW'], U=6, mw=460, off={'H': (0, -2.4), 'W': (0, 5.4), 'U': (3.8, -0.4)})
C = {'HQW': BLUE, 'HWU': GREEN, 'UWR': RED}
n = lambda t: cv(C[t], t)
p = lambda t, op=.42: f.poly(t, C[t], op)
def vnutri(t, s, dx=0, dy=1.1, size=3.4):
    return f.txt(tuple(sum(PT[q][i] for q in t) / 3 for i in (0, 1)), s, dx, dy, LAB, size)
def chasti(a, b, k):                                                     # засечки: ab из k равных частей
    (x1, y1), (x2, y2) = f.xy(a), f.xy(b)
    d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    ex, ey = -(y2 - y1) / d * 1.3, (x2 - x1) / d * 1.3
    e = ''
    for i in range(k + 1):
        X, Y = x1 + (x2 - x1) * i / k, y1 + (y2 - y1) * i / k
        e += f"<line x1='{r2(X - ex)}' y1='{r2(Y - ey)}' x2='{r2(X + ex)}' y2='{r2(Y + ey)}' stroke='{LAB}' stroke-width='0.7' stroke-linecap='round'/>"
    return e
UW = f.line('U', 'W', VIO, 1.6)   # проведённая сторона
HWR = f.poly('HWR', GOLD, 0, 1.3)                                        # контур разрезанного треугольника
_t = (-5 * 7 + 12 * 12) / (7 * 7 + 12 * 12)
HW = (11 + 7 * _t, 12 - 12 * _t)                                                         # основание перпендикуляра из W на HR
HH = (11, 0)                                                             # из H на QR
sr = lambda a, b: tuple((f.PT.get(a, a)[i] + f.PT.get(b, b)[i]) / 2 for i in (0, 1))
vW = f.line('W', HW, LAB, .7, True) + f.pryamoy(HW, 'W', 'R', LAB) + f.txt(sr('W', HW), 'h', 1.6, 4.2, LAB)
vH = f.line('H', HH, LAB, .7, True) + f.pryamoy(HH, 'H', 'R', LAB) + f.txt((11, 3.4), 'h', 2.2, 1, LAB)

V = {}
V['б) Чему равна площадь четырёхугольника HQWU?'] = f.uslovie()
V['а отрезка UW на чертеже нет ⇒ проведём UW.'] = f.risunok(p('UWR', .3) + UW, f"{n('UWR')} — спрошенный треугольник, {cv(VIO, 'UW')} — проведённая сторона")
V['UW разрезал HWR на HWU и UWR.'] = f.risunok(p('HWU') + p('UWR') + HWR + UW, f"{cv(GOLD, 'HWR')} разрезан на {n('HWU')} и {n('UWR')}")
s = ''.join(p(t) for t in C) + UW + ''.join(vnutri(t, t, size=2.9) for t in C)
V['на три треугольника HQW, HWU и UWR.'] = f.risunok(s)
V['UWR — один из трёх треугольников.'] = f.risunok(p('UWR') + UW, f"а) площадь UWR: {n('UWR')}")
V['HQWU состоит из HQW и HWU.'] = f.risunok(p('HQW') + p('HWU') + UW, f"б) площадь HQWU: {n('HQW')} и {n('HWU')}")
s = ''.join(p(t) for t in C) + HWR + UW + vnutri('HQW', '25') + vnutri('UWR', '? ②') + vnutri('HWU', '? ③')
s += f.txt('H', 'HWR: ? ①', 17, 3, GOLD)
V['S(HQW) = 25 → S(HWR) → S(UWR) → S(HWU)'] = f.risunok(s, f"площадь {n('HQW')} известна; ① — площадь всего {cv(GOLD, 'HWR')}; ①, ②, ③ — номера разделов")
s = f.line('U', 'W', DIM, .45) + p('HQW') + HWR + f.line('Q', 'W', BLUE, 1.4) + chasti('Q', 'R', 3) + vH + f.txt((12, 0), '2 · QW', 0, 5.6, GOLD)
V['⇒ WR : QW = 2 : 1.'] = f.risunok(s, f"{n('HQW')} и {cv(GOLD, 'HWR')}: вершина H общая, высота h одна")
V['основания UR и HR лежат на одной прямой HR'] = f.risunok(p('UWR') + HWR + UW + vW, f"{n('UWR')} и {cv(GOLD, 'HWR')}: вершина W общая, высота h одна")
s = p('HWU', .3) + p('UWR', .3) + UW + f.line('H', 'U', GREEN, 1.4) + f.line('U', 'R', RED, 1.4) + chasti('H', 'R', 5)
s += f.txt(sr('H', 'U'), '2/5 · HR', 9.5, 0, GREEN) + f.txt(sr('U', 'R'), '3/5 · HR', 9.5, 0, RED)
V['UR = HR − HU = 5/5 · HR − 2/5 · HR = 3/5 · HR'] = f.risunok(s, f"в HR {cv(LAB, '5 равных частей')}: {cv(GREEN, 'HU')} две, {cv(RED, 'UR')} три")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp_glava_03.vis.json'))
