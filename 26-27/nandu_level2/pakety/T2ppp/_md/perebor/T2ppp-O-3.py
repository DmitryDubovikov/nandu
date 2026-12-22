"""T2ppp-O-3: квадрат HNSW, четыре разреза от точек на сторонах (каждый следующий — поворот на 90°) и вертикальный разрез.
Разрез идёт от точки на расстоянии p от угла по направлению (−u, v); 45° — это u = v."""
from fractions import Fraction as F


def sh(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def peresech(P, a, Q, b):
    """Точка пересечения прямых P + t·a и Q + s·b."""
    d = a[0] * b[1] - a[1] * b[0]
    t = F((Q[0] - P[0]) * b[1] - (Q[1] - P[1]) * b[0]) / d
    return P[0] + t * a[0], P[1] + t * a[1]


def chertezh(s, p, u=1, v=1):
    T, n = [(F(p), F(0))], [(F(-u), F(v))]
    for _ in range(3):                                   # поворот на 90° вокруг центра квадрата
        T.append((s - T[-1][1], T[-1][0])); n.append((-n[-1][1], n[-1][0]))
    # разрез i кончается на разрезе i − 1; вершины середины — пересечения соседних разрезов
    W = [peresech(T[i], n[i], T[i - 1], n[i - 1]) for i in range(4)]
    ug = [(0, 0), (s, 0), (s, s), (0, s)]
    chet = [(ug[i], T[i], W[i], T[i - 1]) for i in range(4)]
    assert sum(sh(*q) for q in chet) + sh(*W) == s * s   # без дыр и наложений
    return T, W, chet


otv = lambda s, p, u=1, v=1: (4 * s, sh(*chertezh(s, p, u, v)[1]) / 2)
S1 = lambda s, p, u=1, v=1: sh(*chertezh(s, p, u, v)[2][0])

# чертёж условия: сторона 4 шага, D на трёх шагах от H
T, W, chet = chertezh(F(4), F(3))
assert chet[0] == ((0, 0), (3, 0), (1, 2), (0, 1)) and set(W) == {(1, 2), (2, 1), (3, 2), (2, 3)}
assert {sh(*q) for q in chet} == {F(7, 2)}
assert 2 * 1 + 3 * F(1, 2) == F(7, 2)                     # первая формула: две клетки и три половины

shag = [F(k, 4) for k in range(1, 161)]
assert {otv(4 * x, 3 * x) for x in shag if S1(4 * x, 3 * x) == 350} == {(160, 100)}
# без площади
assert len({otv(4 * x, 3 * x) for x in shag}) > 1
# без «четыре равных отрезка»: разрезы под 45°, но точки в других местах
# S(HDLG) = (s² − 2 · (s − p)²) : 4 = 350 выполнимо при разных s — периметр не один
def bez_dolej(s):
    p = s - ((s * s - 1400) / 2) ** .5
    assert s / 2 < p < s and abs(float(S1(F(s), F(p))) - 350) < 1e-9
    return round(4 * s, 6), round(float(otv(F(s), F(p))[1]), 6)
assert bez_dolej(40) == (160, 100) and bez_dolej(41) != bez_dolej(40)
# без «вдоль сторон или под углом 45°»: точки те же, направление разрезов другое — отношение S(HDLG) : S(HNSW) меняется
dolya = lambda u, v: (S1(F(4), F(3), u, v) / 16, sh(*chertezh(F(4), F(3), u, v)[1]) / 16)
assert dolya(1, 1) != dolya(5, 4)
print('ok: x = 10, P(HNSW) = 160, S(треугольника) = 100; решение одно, лишних данных нет')
