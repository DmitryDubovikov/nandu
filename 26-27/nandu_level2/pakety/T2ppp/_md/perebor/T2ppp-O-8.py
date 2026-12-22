"""T2ppp-O-8: газон b × b, клумба b × w; периметры и площади участков — по координатам контуров."""
from fractions import Fraction as F


def sh(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def P(p):
    return sum(abs(p[i][0] - p[i - 1][0]) + abs(p[i][1] - p[i - 1][1]) for i in range(len(p)))


def uch(b, w):
    n = 2 * w + b
    k1 = [(0, w), (w, w), (w, 0), (w + b, 0), (w + b, w), (n, w), (n, w + b), (w + b, w + b), (w + b, n), (w, n), (w, w + b), (0, w + b)]
    k2 = [(0, 0), (2 * b + w, 0), (2 * b + w, b), (0, b)]
    assert sh(k1) == b * b + 4 * b * w and sh(k2) == 2 * b * b + b * w   # участки сложены из деталей без дыр
    assert P(k1) == 4 * b + 8 * w and P(k2) == 6 * b + 2 * w             # первая формула
    return P(k1), P(k2), sh(k1), sh(k2)


setka = [(F(i, 4), F(j, 4)) for i in range(1, 61) for j in range(1, i)]  # w < b: длинная сторона клумбы — b
R = {q: uch(*q) for q in setka}
assert [q for q, r in R.items() if r[:2] == (36, 34)] == [(5, 2)]
assert R[5, 2][2:] == (65, 60)
for i in (2, 3):
    assert len({r[i] for r in R.values() if r[1] == 34}) > 1 and len({r[i] for r in R.values() if r[0] == 36}) > 1
print('ok: b = 5, w = 2, S(первого) = 65, S(второго) = 60; решение одно, лишних данных нет')
