"""Рисунки условия T2pp-O-2. T = (0, 0) на диагонали GN; GT : TN = 3 : 2, JT : TP = 4 : 1, NP : PV = 1 : 2; y вверх."""
import os
from ris import *
PT = {'G': (-9, 0), 'J': (-6, 9), 'N': (6, 0), 'V': (-7.5, -6.75), 'T': (0, 0), 'P': (1.5, -2.25)}
f = Ris(PT, ['GJ', 'JN', 'NV', 'GV', 'GN', 'JP', 'TV'], U=8, mw=460,
        off={'G': (-3.4, 1.2), 'J': (0, -2.4), 'N': (3.4, 1.2), 'V': (-1, 5), 'T': (2, -1.8), 'P': (1.6, 4.4)})
C = {'GJT': GREEN, 'JNT': RED, 'NPT': VIO, 'PTV': GOLD, 'GTV': BLUE}
n = lambda t: cv(C[t], t)
p = lambda t, op=.42: f.poly(t, C[t], op)
def vnutri(t, s, dx=0, dy=1.1, size=3.4):
    c = tuple(sum(PT[q][i] for q in t) / 3 for i in (0, 1))
    return f.txt(c, s, dx, dy, LAB, size)

V = {}
V['б) Чему равна площадь четырёхугольника GJNV?'] = f.uslovie()
s = p('GJT') + ''.join(p(t, .22) for t in ('JNT', 'NPT', 'PTV', 'GTV'))
s += vnutri('GJT', '120') + vnutri('JNT', '? ①') + vnutri('NPT', '? ②', size=3) + vnutri('PTV', '? ③', size=3) + vnutri('GTV', '? ④')
V['S(GJT) = 120 → S(JNT) → S(NPT) → S(PTV) → S(NTV) → S(GTV)'] = f.risunok(
    s, f"площадь {n('GJT')} известна. Перед шагом ④ сложим площади ② и ③, чтобы получить площадь NTV.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp-O-2.vis.json'))
