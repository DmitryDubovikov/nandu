"""Рисунки главы 4. B = (0, 0), C = (20, 0), D делит BC как 3 : 2, E делит AD как 3 : 1; y вверх."""
import os
from ris import *
PT = {'A': (7, 15), 'B': (0, 0), 'C': (20, 0), 'D': (12, 0), 'E': (10.75, 3.75)}
f = Ris(PT, ['AB', 'BC', 'CA', 'AD', 'BE', 'CE'], U=6, mw=460, off={'D': (0, 4.8), 'E': (3.4, -1.4)})
C = {'ABE': BLUE, 'BDE': GREEN, 'CDE': RED, 'ACE': VIO, 'ABD': GOLD, 'ACD': '#4fd0d0'}
KUSKI = ['ABE', 'BDE', 'CDE', 'ACE']
n = lambda t: cv(C[t], t)
p = lambda t, op=.42: f.poly(t, C[t], op)
def vnutri(t, s, dx=0, dy=1.1, size=3.4):
    return f.txt(tuple(sum(PT[q][i] for q in t) / 3 for i in (0, 1)), s, dx, dy, LAB, size)
def vys(v):                                          # перпендикуляр из v на прямую BC
    q = (PT[v][0], 0)
    return f.line(v, q, LAB, .7, True) + f.pryamoy(q, v, 'B', LAB)

V = {}
V['б) Чему равна площадь треугольника ABC?'] = f.uslovie()
V['на четыре треугольника ABE, BDE, CDE и ACE.'] = f.risunok(''.join(p(t) for t in KUSKI) + ''.join(vnutri(t, t, size=2.9) for t in KUSKI))
V['ACD состоит из ACE и CDE.'] = f.risunok(p('ACE') + p('CDE'), f"а) площадь ACD: {n('ACE')} и {n('CDE')}")
V['ABC состоит из ABD и ACD.'] = f.risunok(p('ABD') + p('ACD'), f"б) площадь ABC: {n('ABD')} и {n('ACD')}")
s = p('BDE') + p('CDE', .25) + p('ACE', .25) + vnutri('BDE', '45') + vnutri('CDE', '? ①') + vnutri('ACE', '? ②')
s += ''.join(f.line(a, b, GOLD, 1.1) for a, b in ('AB', 'BD', 'DA')) + vnutri('ABE', 'S(ABD) = ? ③', 0, 1.1, 2.9)
V['S(BDE) = 45 → S(CDE) и S(ACE) → S(ACD) → S(ABD)'] = f.risunok(s, f"площадь {n('BDE')} известна. На шагах ① и ② найдём части ACD. На шаге ③ соберём ACD и найдём площадь {n('ABD')} в золотом контуре.")
s = p('BDE') + p('CDE') + vys('E') + f.met('B', 'D', 'BD', 'n', GREEN) + f.met('D', 'C', 'DC', 'n', RED)
V['высота из E у них одна.'] = f.risunok(s, f"{n('BDE')} и {n('CDE')}: вершина E общая, пунктир — их высота.")
s = p('ABD') + p('ACD') + vys('A') + f.met('B', 'D', 'BD', 'n', GOLD) + f.met('D', 'C', 'DC', 'n', C['ACD'])
V['высота из A у них одна.'] = f.risunok(s, f"{n('ABD')} и {n('ACD')}: вершина A общая, пунктир — их высота.")
s = p('ABD', .3) + p('ACD', .3) + f.line('B', 'D', GOLD, 1.4) + f.line('D', 'C', C['ACD'], 1.4)
s += ''.join(f.zas((4 * i, 0), col=LAB) for i in range(6)) + f.met('B', 'D', '3 части', 'n', GOLD) + f.met('D', 'C', '2 части', 'n', C['ACD'])
V['BD : DC = S(ABD) : S(ACD) = 3 : 2'] = f.risunok(s, f"больше площадь {n('ABD')} ⇒ больше основание {cv(GOLD, 'BD')}")
s = p('ABD', .3) + p('CDE') + p('ACE') + vnutri('CDE', '30') + vnutri('ACE', '90') + vnutri('ABD', '? ③')
V['S(CDE) = 30, S(ACE) = 90, а ACD'] = f.risunok(s, f"ACD — это {n('ACE')} и {n('CDE')}; площадь {n('ABD')} равна 3/2 площади ACD")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp_glava_04.vis.json'))
