"""T2-O-5: точки в координатах, каждое данное, оба ответа, единственность; нужность данных для решения через длины."""
from math import hypot
def d(p, q): return hypot(p[0] - q[0], p[1] - q[1])
def P(*t): return sum(d(t[i], t[(i + 1) % len(t)]) for i in range(len(t)))
A, B, C, D, E = (0, 0), (20, 0), (20, 15), (0, 15), (0, 30)
assert (d(A, B), d(B, C), d(C, D), d(D, A)) == (20, 15, 20, 15) and d(A, C) == d(B, D)      # прямоугольник
assert A[0] == D[0] == E[0] and A[1] < D[1] < E[1] and d(A, E) == 30                     # D на AE
assert d(C, E) == d(A, C) == 25 and P(A, B, C) == 60
assert (P(A, C, E), P(A, B, C, E)) == (80, 90)
for t in ((A, B, C), (A, C, E), (C, D, E)):
    s = sorted(d(t[i], t[(i + 1) % 3]) for i in range(3)); assert s[0] + s[1] > s[2]

# Чертёж по данным: прямоугольник и E на луче AD с шагом 1/2 см — фигура одна.
nashli = []
for w in range(1, 121):
    for h in range(1, 121):
        for e in range(h + 1, 121):
            a, b, c, k = (0, 0), (w / 2, 0), (w / 2, h / 2), (0, e / 2)
            if w == 40 and h == 30 and e == 60 and d(c, k) == d(a, c) and P(a, b, c) == 60:
                nashli.append((P(a, c, k), P(a, b, c, k)))
assert nashli == [(80, 90)]

# Решение через длины: неизвестные AB, BC, AE, AC, CE; без любого данного хотя бы один ответ не находится.
from fractions import Fraction as F
DAN = {'AB = 20': [1, 0, 0, 0, 0], 'BC = 15': [0, 1, 0, 0, 0], 'AE = 30': [0, 0, 1, 0, 0],
       'CE = AC': [0, 0, 0, 1, -1], 'P(ABC) = 60': [1, 1, 0, 1, 0]}
VOP = {'а': [0, 0, 1, 1, 1], 'б': [1, 1, 1, 0, 1]}
def rang(m):
    m = [[F(v) for v in r] for r in m]; k = 0
    for c in range(5):
        q = next((i for i in range(k, len(m)) if m[i][c]), None)
        if q is None: continue
        m[k], m[q] = m[q], m[k]
        for i in range(len(m)):
            if i != k and m[i][c]:
                z = m[i][c] / m[k][c]; m[i] = [x - z * y for x, y in zip(m[i], m[k])]
        k += 1
    return k
assert rang(list(DAN.values())) == 5
for n in DAN:
    ost = [r for m, r in DAN.items() if m != n]
    plohie = [v for v, r in VOP.items() if rang(ost + [r]) > rang(ost)]
    print(f'без «{n}» не находится:', plohie); assert plohie
print('ok: P(ACE) = 80, P(ABCE) = 90')
