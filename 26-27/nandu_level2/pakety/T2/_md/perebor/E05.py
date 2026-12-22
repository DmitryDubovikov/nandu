"""Глава 5: точки в координатах, каждое данное и оба ответа, единственность (AB, AD, AE с шагом 1/2 до 60 см),
нужность каждого данного для решения через длины сторон."""
from fractions import Fraction as F
from itertools import combinations
from math import hypot, isclose

def d(p, q): return hypot(p[0] - q[0], p[1] - q[1])
def P(*t): return sum(d(t[i], t[(i + 1) % len(t)]) for i in range(len(t)))
ra = lambda u, v: isclose(u, v, abs_tol=1e-9)

def figura(w, h, e):
    A, B, C, D, E = (0, 0), (w, 0), (w, h), (0, h), (e, 0)
    return A, B, C, D, E, (w + e, 0)          # CF параллельна DE, F на прямой AB ⇒ сдвиг C на вектор DE

A, B, C, D, E, f = figura(14, 12, 5)
assert 6 * d(A, B) == 7 * d(B, C) and d(A, E) == 5
assert (f[0] - C[0]) * (E[1] - D[1]) == (f[1] - C[1]) * (E[0] - D[0])          # CF ∥ DE
assert A[0] < E[0] < B[0] < f[0]                                              # порядок точек на прямой
assert (P(A, B, C, D), P(A, E, D), P(C, D, E)) == (52, 30, 42)
assert (d(D, E), d(C, E), d(C, f), d(E, f)) == (13, 15, 13, 14)
assert (P(D, E, f, C), P(E, B, C)) == (54, 36)
for t in ((A, E, D), (C, D, E), (E, B, C), (B, f, C)):
    s = sorted(d(t[i], t[(i + 1) % 3]) for i in range(3)); assert s[0] + s[1] > s[2]

nashli = []
for w2 in range(1, 121):
    for h2 in range(1, 121):
        w, h = w2 / 2, h2 / 2
        if 6 * w != 7 * h or 2 * (w + h) != 52: continue
        for e2 in range(1, w2):
            e = e2 / 2; T = figura(w, h, e)
            if e == 5 and ra(P(T[0], T[4], T[3]), 30) and ra(P(T[2], T[3], T[4]), 42):
                nashli.append((w, h, e, P(T[3], T[4], T[5], T[2]), P(T[4], T[1], T[2])))
assert nashli == [(14, 12, 5, 54, 36)], nashli

# Решение через длины: неизвестные AB, AD, AE, DE, CE (CF = DE, EF = AB); данные и вопросы линейны.
DAN = {'6AB = 7BC': [6, -7, 0, 0, 0], 'AE = 5': [0, 0, 1, 0, 0], 'P(ABCD)': [2, 2, 0, 0, 0],
       'P(AED)': [0, 1, 1, 1, 0], 'P(CDE)': [1, 0, 0, 1, 1]}
VOP = {'а': [2, 0, 0, 2, 0], 'б': [1, 1, -1, 0, 1]}
def rang(m):
    m = [[F(v) for v in r] for r in m]; k = 0
    for c in range(5):
        p = next((i for i in range(k, len(m)) if m[i][c]), None)
        if p is None: continue
        m[k], m[p] = m[p], m[k]
        for i in range(len(m)):
            if i != k and m[i][c]:
                q = m[i][c] / m[k][c]; m[i] = [a - q * b for a, b in zip(m[i], m[k])]
        k += 1
    return k
assert rang(list(DAN.values())) == 5
for ubrat in DAN:
    ost = [r for n, r in DAN.items() if n != ubrat]
    plohie = [v for v, r in VOP.items() if rang(ost + [r]) > rang(ost)]
    print(f'без «{ubrat}» не находится:', plohie)
    assert plohie
print('ok: единственное решение, P(DEFC) = 54, P(EBC) = 36')
