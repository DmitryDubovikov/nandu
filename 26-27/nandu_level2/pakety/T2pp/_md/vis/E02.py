"""Рисунки главы 2. O = (0, 0) — пересечение диагоналей; HO : OV = 5 : 2, S(BOV) = 4/3 · S(ORV); y вверх."""
import os
from ris import *
PT = {'B': (-8, 0.8), 'H': (3.5, 9), 'R': (6, -0.6), 'V': (-1.4, -3.6), 'O': (0, 0)}
f = Ris(PT, ['BH', 'HR', 'RV', 'BV', 'BR', 'HV'], U=7, mw=460, off={'O': (-2.6, -1.8), 'B': (-3.4, 1.2), 'R': (3.4, 1.2)})
C = {'BOH': BLUE, 'HOR': GREEN, 'ORV': RED, 'BOV': VIO}
n = lambda t: cv(C[t], t)
p = lambda t, op=.42: f.poly(t, C[t], op)
def vnutri(t, s, dx=0, dy=1.1, size=3.4):
    c = tuple(sum(PT[q][i] for q in t) / 3 for i in (0, 1))
    return f.txt(c, s, dx, dy, LAB, size)
def chasti(a, b, k):                                                     # засечки: ab из k равных частей
    (x1, y1), (x2, y2) = f.xy(a), f.xy(b)
    d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    ex, ey = -(y2 - y1) / d * 1.3, (x2 - x1) / d * 1.3
    e = ''
    for i in range(k + 1):
        X, Y = x1 + (x2 - x1) * i / k, y1 + (y2 - y1) * i / k
        e += f"<line x1='{r2(X - ex)}' y1='{r2(Y - ey)}' x2='{r2(X + ex)}' y2='{r2(Y + ey)}' stroke='{LAB}' stroke-width='0.7' stroke-linecap='round'/>"
    return e
def vysota(v, a, b, dx, dy, k=.5):                                       # перпендикуляр из v на прямую ab, подпись h
    V0, A, B = PT[v], PT[a], PT[b]
    ux, uy = B[0] - A[0], B[1] - A[1]
    t = ((V0[0] - A[0]) * ux + (V0[1] - A[1]) * uy) / (ux * ux + uy * uy)
    H = (A[0] + ux * t, A[1] + uy * t)
    m = (V0[0] + (H[0] - V0[0]) * k, V0[1] + (H[1] - V0[1]) * k)
    return f.line(v, H, LAB, .7, True) + f.pryamoy(H, v, a, LAB) + f.txt(m, 'h', dx, dy, LAB)

V = {}
V['б) Чему равна площадь четырёхугольника BHRV?'] = f.uslovie()
V['на четыре треугольника BOH, HOR, ORV и BOV.'] = f.risunok(''.join(p(t) for t in C) + ''.join(vnutri(t, t, size=3) for t in C))
V['BRV состоит из ORV и BOV.'] = f.risunok(p('ORV') + p('BOV'), f"а) площадь BRV: {n('ORV')} и {n('BOV')}")
V['BHRV состоит из BOH, HOR, ORV и BOV.'] = f.risunok(''.join(p(t) for t in C), f"б) площадь BHRV: {n('BOH')}, {n('HOR')}, {n('ORV')} и {n('BOV')}")

s = p('HOR') + ''.join(p(t, .22) for t in ('ORV', 'BOV', 'BOH'))
s += vnutri('HOR', '75') + vnutri('ORV', '? ①', size=3.2) + vnutri('BOV', '? ②', size=3.2) + vnutri('BOH', '? ③')
V['S(HOR) = 75 → S(ORV) → S(BOV) → S(BOH)'] = f.risunok(s, f"площадь {n('HOR')} известна; ①, ② и ③ — номера разделов")

s = p('HOR') + p('ORV') + f.line('H', 'O', GREEN, 1.4) + f.line('O', 'V', RED, 1.4) + vysota('R', 'H', 'V', 0, -1.4)
V['У ORV и HOR общая вершина R'] = f.risunok(s, f"{n('ORV')} и {n('HOR')}: высота h из R на прямую HV одна")
s = p('HOR', .25) + p('ORV', .25) + f.line('H', 'O', GREEN, 1.4) + f.line('O', 'V', RED, 1.4) + chasti('H', 'V', 7)
s += f.txt((1.75, 4.5), '5', -3.2, .6, GREEN) + f.txt((-.7, -1.8), '2', -4.2, .4, RED)
V['HO : OV = (7 − 2) : 2 = 5 : 2'] = f.risunok(s, f"в HV {cv(LAB, '7 равных частей')}: в {cv(RED, 'OV')} две, в {cv(GREEN, 'HO')} пять")

s = p('BOV') + p('ORV') + vnutri('ORV', '30', size=3.2)
V['S(BOV) = 4/3 · S(ORV) = 4/3 · 30 = 40'] = f.risunok(s, f"площадь {n('BOV')} сравнили с площадью {n('ORV')}")

s = p('BOH') + p('BOV') + f.line('H', 'O', BLUE, 1.4) + f.line('O', 'V', VIO, 1.4) + chasti('H', 'V', 7) + vysota('B', 'H', 'V', 0, 4, .6)
s += f.txt((1.75, 4.5), '5', 3.2, 1.6, BLUE) + f.txt((-.7, -1.8), '2', 4, 3.4, VIO) + f.txt((-2.1, -.65), '40', 0, 1.1, LAB, 3.2)
V['HO : OV = 5 : 2.'] = f.risunok(s, f"{n('BOH')} и {n('BOV')}: высота h из B на прямую HV одна, основания HO и OV — 5 и 2 равные части")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp_glava_02.vis.json'))
