"""Глава 4: точки в координатах, данные, ответы, единственность (шаг 1/4 см), лишних данных нет."""
from fractions import Fraction as F


def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def P(*p):      # периметр фигуры, стороны которой идут вдоль осей
    return sum(abs(p[i][0] - p[i - 1][0]) + abs(p[i][1] - p[i - 1][1]) for i in range(len(p)))


def pokryto(rects, celoe):
    """Детали (x, y, w, h) не накладываются и лежат в объединении прямоугольников celoe; площади совпадают."""
    for i, (a, b, w, h) in enumerate(rects):
        assert any(X <= a and Y <= b and a + w <= X + W and b + h <= Y + H for X, Y, W, H in celoe)
        for c, d, u, v in rects[:i]:
            assert a + w <= c or c + u <= a or b + h <= d or d + v <= b
    assert sum(r[2] * r[3] for r in rects) == sum(r[2] * r[3] for r in celoe)


def ex1(l, s):      # плитка l × s, четыре столбца и четыре ряда
    D, E, Fv, G = (0, 0), (4 * l, 0), (4 * l, 4 * s), (0, 4 * s)
    H, K, L, T = (2 * l, 0), (4 * l, s), (l, 4 * s), (0, 3 * s)
    pl = [(i * l, j * s, l, s) for i in range(4) for j in range(4)]
    assert len(pl) == 16
    kuski = S(D, H, T), S(E, K, H), S(Fv, L, K), S(G, T, L)
    assert S(H, K, L, T) == S(D, E, Fv, G) - sum(kuski)
    return P(D, E, Fv, G), S(H, K, L, T), kuski, pl, (H, K, L, T)


def ex2(w, h):      # деталь w × h; по условию квадрат, w == h
    M, N, U, W, Vv, Q, R, Z = [(a * w, b * h) for a, b in ((0, 0), (6, 0), (6, 5), (4, 5), (4, 3), (0, 3), (0, 2), (0, 5))]
    pl = [(i * w, j * h, w, h) for i in range(6) for j in range(3)] + [(i * w, j * h, w, h) for i in (4, 5) for j in (3, 4)]
    assert len(pl) == 22
    kuski = S(M, N, R), S(U, W, N), S(Z, R, W)
    assert S(R, W, N) == S(M, N, U, Z) - sum(kuski)
    return P(M, N, U, W, Vv, Q), S(R, W, N), kuski, pl, (R, W, N)


p1, s1, k1, pl1, q1 = ex1(F(6), F(3))
pokryto(pl1, [(0, 0, 24, 12)])
assert (p1, s1, k1) == (72, 126, (54, 18, 81, 9))
p2, s2, k2, pl2, q2 = ex2(F(4), F(4))
pokryto(pl2, [(0, 0, 24, 12), (16, 12, 8, 8)])
assert (p2, s2, k2) == (88, 208, (96, 80, 96))

# готовой формулы нет: ни параллельных сторон, ни сторон вдоль осей, ни прямых углов
for q in (q1, q2):
    v = [(q[i][0] - q[i - 1][0], q[i][1] - q[i - 1][1]) for i in range(len(q))]
    assert all(a and b for a, b in v)
    for i in range(len(v)):
        for j in range(i):
            assert v[i][0] * v[j][1] != v[i][1] * v[j][0]
            assert v[i][0] * v[j][0] + v[i][1] * v[j][1] != 0

# единственность и отсутствие лишних данных
set_ = [F(i, 4) for i in range(1, 81)]
r1 = [(l, s, *ex1(l, s)[:2]) for l in set_ for s in set_]
assert [(l, s, a) for l, s, p, a in r1 if l == 2 * s and p == 72] == [(6, 3, 126)]
assert len({a for l, s, p, a in r1 if l == 2 * s}) > 1          # без периметра
assert len({a for l, s, p, a in r1 if p == 72}) > 1             # без «вдвое больше»
r2 = [(w, h, *ex2(w, h)[:2]) for w in set_ for h in set_]
assert [(w, h, a) for w, h, p, a in r2 if w == h and p == 88] == [(4, 4, 208)]
assert len({a for w, h, p, a in r2 if w == h}) > 1              # без периметра
assert len({a for w, h, p, a in r2 if p == 88}) > 1             # без «квадратов»
print('ok: пример 1 — x = 3, S(HKLT) = 126; пример 2 — x = 4, S(RWN) = 208; решения единственны, лишних данных нет')
