"""Глава 13: треугольники LQW ⊃ FNZ ⊃ GPV ⊃ DHU, площади 18 : 6 : 3 : 1, закрашены две рамки, вместе 182 см²."""
from fractions import Fraction as F
from itertools import product
PT = {'L': ('0', '0'), 'Q': ('10', '18'), 'W': ('18', '0'), 'F': ('4', '2'), 'N': ('8', '12.6'), 'Z': ('14', '1.5'),
      'G': ('5.1', '3'), 'P': ('8.2', '10.5'), 'V': ('12.3', '3'), 'D': ('6.3', '4.4'), 'H': ('8.55', '8.15'), 'U': ('10.8', '3.9')}
PT = {n: (F(x) * F(13, 9), F(y)) for n, (x, y) in PT.items()}    # растяжение по x: S(DHU) = 13
vek = lambda a, b, p: (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
S = lambda t: abs(sum(PT[a][0] * PT[b][1] - PT[b][0] * PT[a][1] for a, b in zip(t, t[1:] + t[:1]))) / 2
def vnutri(a, b):    # все вершины треугольника a строго внутри треугольника b
    return all(len({vek(PT[p], PT[q], PT[v]) > 0 for p, q in zip(b, b[1:] + b[:1])}) == 1 and
               all(vek(PT[p], PT[q], PT[v]) != 0 for p, q in zip(b, b[1:] + b[:1])) for v in a)
assert vnutri('DHU', 'GPV') and vnutri('GPV', 'FNZ') and vnutri('FNZ', 'LQW')
# данные условия — по координатам
assert S('GPV') == 3 * S('DHU') and S('FNZ') == 2 * S('GPV') and S('LQW') == 3 * S('FNZ')
def ramka(b, a):     # рамка без вычитания: шесть треугольников между контурами (вершины идут в одном порядке)
    s = F(0)
    for i in range(3):
        j = (i + 1) % 3
        for t in (b[i] + b[j] + a[j], b[i] + a[j] + a[i]):
            s += S(t)
    return s
vneshn, sred, vnutr = ramka('LQW', 'FNZ'), ramka('FNZ', 'GPV'), ramka('GPV', 'DHU')
assert vneshn == S('LQW') - S('FNZ') and sred == S('FNZ') - S('GPV') and vnutr == S('GPV') - S('DHU')
assert vneshn + vnutr == 182
assert S('DHU') == 13 and S('LQW') == 234 and sred + S('DHU') == 52 == S('LQW') - 182

# единственность и лишние данные: s — площадь DHU с шагом 1/4, p, q, r — во сколько раз больше следующая площадь
def otvet(s, p, q, r):
    d, g, f, l = s, s * p, s * p * q, s * p * q * r
    return (l - f) + (g - d), (l, d + f - g)
setka = [F(i, 4) for i in range(1, 2001)]
assert [s for s in setka if otvet(s, 3, 2, 3)[0] == 182] == [13]
raz = [F(i, 2) for i in range(3, 21)]
bez = [{otvet(s, 3, 2, 3)[1] for s in setka}]
for i in range(3):
    m = set()
    for s, k in product(setka[:400], raz):
        t = [3, 2, 3]; t[i] = k
        z, o = otvet(s, *t)
        if z == 182: m.add(o)
    bez.append(m)
assert all(len({o[j] for o in m}) > 1 for m in bez for j in (0, 1)), [len(m) for m in bez]
print('ok: S(DHU) = 13, ответы 234 и 52; решение единственно, лишних данных нет')
