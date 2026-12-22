"""Глава 3: точки в координатах, данные, ответы, единственность (шаг 1/2 см), лишних данных нет."""
from fractions import Fraction as F


def S(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def figura(m, e, q):
    """m и e — длинная и короткая стороны закрашенного пятиугольника, q — сторона квадратика.
    Белый пятиугольник стоит на стороне LNZU ровно под квадратиком; чертёж переходит в себя при повороте на 90°."""
    n = 2 * m + q
    z = F(0)
    ug, bel = [[(z, z), (m, z), (m, e), (e, m), (z, m)]], [[(m, z), (m + q, z), (m + q, e), (n - e, m), (m, m)]]
    rot = lambda P: [(n - y, x) for x, y in P]
    for _ in range(3):
        ug.append(rot(ug[-1])); bel.append(rot(bel[-1]))
    return n, ug, bel, [(m, m), (m + q, m), (m + q, m + q), (m, m + q)]


def vnutri(p, P):       # строго внутри многоугольника (луч вправо), точка не на разрезах
    k = 0
    for a, b in zip(P, P[1:] + P[:1]):
        if (a[1] > p[1]) != (b[1] > p[1]):
            k += a[0] + (p[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1]) > p[0]
    return k % 2 == 1


def pokryto(m, e, q):   # детали покрывают LNZU без дыр и наложений
    n, U, B, Q = figura(m, e, q)
    d = U + B + [Q]
    assert sum(map(S, d)) == n * n
    for i in range(40):
        for j in range(40):
            p = (n * (i + F(1, 5)) / 40, n * (j + F(1, 7)) / 40)
            assert sum(vnutri(p, P) for P in d) == 1


storony = lambda P: sorted((P[i][0] - P[i - 1][0]) ** 2 + (P[i][1] - P[i - 1][1]) ** 2 for i in range(5))
n, U, B, Q = figura(F(16), F(8), F(8))
pokryto(F(16), F(8), F(8))
for D in (U, B):
    assert all(storony(P) == storony(D[0]) and S(P) == S(D[0]) for P in D)
assert storony(U[0]) == [64, 64, 128, 256, 256]          # две стороны 8, две 16, наклонная
assert (S(B[0]), n, S(U[0]), S(Q)) == (160, 40, 224, 64)
# вершины в узлах сетки с шагом 8, разрезы вдоль сторон или под 45°
for P in U + B + [Q]:
    for a, b in zip(P, P[1:] + P[:1]):
        d = abs(a[0] - b[0]), abs(a[1] - b[1])
        assert a[0] % 8 == a[1] % 8 == 0 and (0 in d or d[0] == d[1])


def kletki(P):          # сколько целых клеток и половин в детали
    pr = [(F(1, 5), F(2, 7)), (F(2, 7), F(1, 5)), (F(4, 5), F(5, 7)), (F(5, 7), F(4, 5)),
          (F(1, 5), F(5, 7)), (F(2, 7), F(4, 5)), (F(4, 5), F(2, 7)), (F(5, 7), F(1, 5))]
    k = [sum(vnutri((8 * (i + a), 8 * (j + b)), P) for a, b in pr) for i in range(5) for j in range(5)]
    return k.count(8), sum(0 < t < 8 for t in k)


assert all(kletki(P) == (2, 1) for P in B) and all(kletki(P) == (3, 1) for P in U)
# обход вычитанием даёт то же, но сначала нужны сторона LNZU и площадь закрашенного
assert n * n - 4 * S(U[0]) - S(Q) == 4 * 160

# единственность и отсутствие лишних данных: перебор трёх длин с шагом 1/2 см
st = [F(i, 2) for i in range(1, 81)]
R = []
for m in st:
    for q in st:
        for e in st:
            if e >= m:
                break
            nn, UU, BB, QQ = figura(m, e, q)
            R.append((e == q, m == 2 * q, S(BB[0]) == 160, (nn, S(UU[0])), (m, e, q)))
otv = lambda bez=None: {r[3]: r[4] for r in R if all(r[i] for i in range(3) if i != bez)}
assert set(otv()) == {(40, 224)}
assert len(otv(2)) > 1                               # без площади 160
# без любого из двух сравнений сторон второго набора на сетке 1/2 см нет, но вне её он есть
for m, e, q in ((F(232, 13), F(216, 13), F(116, 13)),      # без «две стороны равны стороне квадратика»
                (F(496, 29), F(152, 29), F(152, 29))):     # без «вдвое длиннее»
    nn, UU, BB, QQ = figura(m, e, q)
    pokryto(m, e, q)
    assert (m == 2 * q) != (e == q) and e < m and S(BB[0]) == 160 and nn != 40 and S(UU[0]) != 224
print('ok: x = 8, сторона LNZU = 40, закрашенный пятиугольник 224; решение единственно, лишних данных нет')
