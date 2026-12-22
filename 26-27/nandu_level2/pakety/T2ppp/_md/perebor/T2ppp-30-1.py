"""T2ppp-30-1: семь квадратов трёх размеров, периметр фигуры 144. Точки в координатах, данные, ответы, единственность,
нет лишних данных. Периметр считается по клеткам сжатых координат, стороны — перебором по сетке 1/2 см."""
from fractions import Fraction as F
from itertools import product
S = lambda *p: abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def perimetr(det):
    """Периметр объединения прямоугольников (x0, y0, x1, y1); заодно проверка: наложений нет."""
    X, Y = (sorted({r[i] for r in det} | {r[i + 2] for r in det}) for i in (0, 1))
    n = {(i, j): sum(r[0] <= X[i] < r[2] and r[1] <= Y[j] < r[3] for r in det) for i in range(len(X) - 1) for j in range(len(Y) - 1)}
    assert max(n.values()) == 1
    p = 0
    for (i, j), k in n.items():
        if k:
            for d, e, l in ((1, 0, Y[j + 1] - Y[j]), (-1, 0, Y[j + 1] - Y[j]), (0, 1, X[i + 1] - X[i]), (0, -1, X[i + 1] - X[i])):
                if not n.get((i + d, j + e)): p += l
    return p


def figura(L, M, s):
    """L, M, s — списки (ширина, высота) больших, средних, малых снизу вверх. None — вдоль FN или UK суммы не равны."""
    if sum(h for _, h in L) != sum(h for _, h in M) or sum(h for _, h in s) != M[1][1]: return None
    det, y = [], 0
    for w, h in L: det.append((-w, y, 0, y + h)); y += h       # прямая FN — ось x = 0
    y = 0
    for w, h in M: det.append((0, y, w, y + h)); y += h
    y = M[0][1]
    for w, h in s: det.append((M[1][0], y, M[1][0] + w, y + h)); y += h
    N, T = (0, 0), (0, M[0][1] + M[1][1])
    E = (M[1][0] + s[0][0], M[0][1] + s[0][1])
    return det, perimetr(det), 2 * (L[0][0] + L[0][1]), S(N, T, E)


kv = lambda *a: [(t, t) for t in a]
r = [i * F(1, 2) for i in range(1, 121)]

# чертёж ответа: стороны 18, 12, 6
det, P, a, b = figura(kv(18, 18), kv(12, 12, 12), kv(6, 6))
assert (P, a, b) == (144, 72, 216)
assert all(x1 - x0 == y1 - y0 for x0, y0, x1, y1 in det)
assert sum((r_[2] - r_[0]) * (r_[3] - r_[1]) for r_ in det) == 2 * 324 + 3 * 144 + 2 * 36 == 1152
# обход края по вершинам даёт те же периметр и площадь: дыр и наложений нет
kr = [(-18, 0), (12, 0), (12, 12), (18, 12), (18, 24), (12, 24), (12, 36), (-18, 36)]
assert S(*kr) == 1152 and sum(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in zip(kr, kr[1:] + kr[:1])) == 144
# в треугольнике NTE прямого угла нет; TW — высота
N, T, E, W = (0, 0), (0, 24), (18, 18), (18, 24)
sk = lambda v, p, q: (p[0] - v[0]) * (q[0] - v[0]) + (p[1] - v[1]) * (q[1] - v[1])
assert all((sk(N, T, E), sk(T, N, E), sk(E, N, T))) and sk(T, N, W) == 0 and S(N, T, E) == F(24 * 18, 2)

# единственность: все тройки сторон по сетке 1/2 см
resh = []
for l, m in product(r, r):
    if 2 * l != 3 * m: continue
    for s in r:
        t = figura(kv(l, l), kv(m, m, m), kv(s, s))
        if t and t[1] == 144: resh.append((l, m, s) + t[2:])
assert resh == [(18, 12, 6, 72, 216)], resh
print('ok: стороны 18, 12, 6; P(большого) = 72, S(NTE) = 216; решение единственно')


def mnogo(varianty):
    """Среди вариантов с периметром 144 есть другие ответы."""
    otv = {t[2:] for t in varianty if t and t[1] == 144}
    return bool(otv - {(72, 216)})


# без периметра
assert figura(kv(3, 3), kv(2, 2, 2), kv(1, 1))[2:] != (72, 216)
# без слова «квадраты»: равные прямоугольники
assert mnogo(figura([(w, 18)] * 2, [(v, 12)] * 3, [(6, 6)] * 2) for w in r for v in r[:60])
R = [F(i) for i in range(1, 41)]
# без равенства больших, средних, малых
assert mnogo(figura(kv(p, 3 * m - p), kv(m, m, m), kv(m / 2, m / 2)) for m in R for p in r if p < 3 * m)
assert mnogo(figura(kv((2 * m + n) / 2, (2 * m + n) / 2), kv(m, n, m), kv(n / 2, n / 2)) for m in r[:60] for n in r[:60])
assert mnogo(figura(kv(3 * m / 2, 3 * m / 2), kv(m, m, m), kv(p, m - p)) for m in r[:60] for p in [q / 2 for q in r] if p < m)
print('ok: без любого одного данного ответы не единственны')
