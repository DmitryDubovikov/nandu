"""Рисунки главы 1. L = (0, 0), M = (16, 0), P делит LM как 1 : 3, T делит KP как 4 : 1; y вверх."""
import os
from ris import *
PT = {'K': (12, 14), 'L': (0, 0), 'M': (16, 0), 'P': (4, 0), 'T': (5.6, 2.8)}
f = Ris(PT, ['KL', 'LM', 'MK', 'KP', 'TL', 'TM'], U=6, mw=460, off={'P': (3.2, 4.6), 'T': (4.8, -1)})
C = {'KLT': BLUE, 'LPT': GREEN, 'PTM': RED, 'KTM': VIO}
n = lambda t: cv(C[t], t)
p = lambda t, op=.42: f.poly(t, C[t], op)
def tsentr(t):
    return tuple(sum(PT[q][i] for q in t) / 3 for i in (0, 1))
def vnutri(t, s, dx=0, dy=1.1, size=3.4):
    return f.txt(tsentr(t), s, dx, dy, LAB, size)
def chasti(a, b, k):                                                     # засечки: ab из k равных частей
    (x1, y1), (x2, y2) = f.xy(a), f.xy(b)
    d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    ex, ey = -(y2 - y1) / d * 1.3, (x2 - x1) / d * 1.3
    e = ''
    for i in range(k + 1):
        X, Y = x1 + (x2 - x1) * i / k, y1 + (y2 - y1) * i / k
        e += f"<line x1='{r2(X - ex)}' y1='{r2(Y - ey)}' x2='{r2(X + ex)}' y2='{r2(Y + ey)}' stroke='{LAB}' stroke-width='0.7' stroke-linecap='round'/>"
    return e
HT = (5.6, 0)                                                            # основание перпендикуляра из T на LM
k = -4 * 8 / 260
HL = (4 + 8 * k, 14 * k)                                                 # из L на прямую KP (за точкой P)

V = {}
V['б) Чему равна площадь четырёхугольника KLMT?'] = f.uslovie()
s = ''.join(p(t) for t in C) + ''.join(vnutri(t, t, size=2.9) for t in C)
V['на четыре треугольника KLT, LPT, PTM и KTM.'] = f.risunok(s)
V['KLT — один из четырёх треугольников.'] = f.risunok(p('KLT'), f"а) площадь {n('KLT')}")
V['KLMT состоит из KLT, LPT и PTM.'] = f.risunok(p('KLT') + p('LPT') + p('PTM'), f"б) площадь KLMT: {n('KLT')}, {n('LPT')} и {n('PTM')}")

# врезка: пример на числах, не из задачи
V['основания 4 и 6, высота 5.'] = figure(
    "<svg viewBox='0 0 82 48' role='img' aria-label='Два треугольника с одной высотой' style='max-width:380px'>"
    f"<polygon points='4,39 32,39 53,4' fill='{BLUE}' fill-opacity='0.4' stroke='{BLUE}' stroke-width='0.8' stroke-linejoin='round'/>"
    f"<polygon points='32,39 74,39 53,4' fill='{GREEN}' fill-opacity='0.4' stroke='{GREEN}' stroke-width='0.8' stroke-linejoin='round'/>"
    f"<line x1='53' y1='4' x2='53' y2='39' stroke='{LAB}' stroke-width='0.7' stroke-dasharray='1.4 1.1'/>"
    f"<path d='M53 36.8h2.2V39' fill='none' stroke='{LAB}' stroke-width='0.5'/>"
    + ''.join(f"<text x='{x}' y='{y}' fill='{c}' font-size='3' text-anchor='middle' font-weight='600'>{t}</text>" for x, y, c, t in
              [(58, 27, LAB, 'h = 5'), (18, 43.4, BLUE, '4'), (53, 43.4, GREEN, '6'), (28, 32, BLUE, '10'), (46, 32, GREEN, '15')])
    + '</svg>', 'Для синего треугольника высота проходит снаружи. Площади равны 4 · 5 : 2 = 10 и 6 · 5 : 2 = 15. Получилось 10 : 15 = 4 : 6 = 2 : 3.')

vT = f.line('T', HT, LAB, .7, True) + f.pryamoy(HT, 'T', 'M', LAB)
s = p('LPT') + p('PTM') + vT + f.txt((5.6, 1.1), 'h', 2.2, 1, LAB)
V['из T перпендикуляр h к прямой LM.'] = f.risunok(s, f"{n('PTM')} и {n('LPT')}: вершина T общая, высота h одна.")
s = p('LPT', .3) + p('PTM', .3) + f.line('L', 'P', GREEN, 1.4) + f.line('P', 'M', RED, 1.4) + chasti('L', 'M', 4)
s += f.met('L', 'P', 'LP', 'n', GREEN) + f.met('P', 'M', '3 · LP', 'n', RED)
V['PM = LM − LP = 4 · LP − LP = 3 · LP'] = f.risunok(s, f"в LM {cv(LAB, 'четыре равные части')}: {cv(GREEN, 'LP')} одна, {cv(RED, 'PM')} три")
s = p('PTM') + p('LPT', .25) + p('KLT', .25) + vnutri('PTM', '42') + vnutri('LPT', '? ①') + vnutri('KLT', '? ②', .6, 1.1, 3)
V['S(PTM) = 42 → S(LPT) → S(KLT)'] = f.risunok(s, f"площадь {n('PTM')} известна; ① и ② — номера разделов")
vL = f.line('P', HL, LAB, .5, True) + f.line('L', HL, LAB, .7, True) + f.pryamoy(HL, 'L', 'P', LAB)
s = p('KLT') + p('LPT') + vL + vnutri('LPT', '14')
V['падает на продолжение отрезка KP за точку P.'] = f.risunok(s, f"{n('KLT')} и {n('LPT')}: вершина L общая, высота из L на прямую KP одна.", niz=4)
s = p('KLT', .3) + p('LPT', .3) + f.line('K', 'T', BLUE, 1.4) + f.line('T', 'P', GREEN, 1.4) + chasti('K', 'P', 5)
s += f.met('K', 'T', '4 · TP', 'p', BLUE) + f.txt((4.8, 1.4), 'TP', 4.8, 1.8, GREEN)
V['KT = KP − TP = 5 · TP − TP = 4 · TP'] = f.risunok(s, f"в KP {cv(LAB, 'пять равных частей')}: {cv(GREEN, 'TP')} одна, {cv(BLUE, 'KT')} четыре")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp_glava_01.vis.json'))
