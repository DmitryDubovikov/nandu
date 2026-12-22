"""Глава 6: вертушка из четырёх равных деталей с общей вершиной H, длинная сторона = 4 короткие, периметр детали 70. Длины — по сетке 1/4 см."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def otv(lev, verh, prav, niz):
    """Деталь — (короткая, длинная): левая, верхняя, правая, нижняя. Ответы — по координатам, H = (0, 0)."""
    N, U, E = (-lev[1], 0), (-lev[1], lev[0]), (0, lev[0])
    T, Fv, P = (0, verh[1]), (prav[1], 0), (-niz[0], -niz[1])
    return S(N, U, E, T, Fv), S(P, Fv, T)

# 1. детали 1 × 4 равны и не накладываются: каждая клетка сетки покрыта не больше чем одной деталью, всего 16 клеток
D = [(-4, 0, 0, 1), (0, 0, 1, 4), (0, -1, 4, 0), (-1, -4, 0, 0)]
assert all(sorted((c - a, d - b)) == [1, 4] and (0, 0) in [(x, y) for x in (a, c) for y in (b, d)] for a, b, c, d in D)
kl = [sum(a <= i < c and b <= j < d for a, b, c, d in D) for i in range(-4, 4) for j in range(-4, 4)]
assert max(kl) == 1 and sum(kl) == 16
H, N, U, E, T, Fv, J, P, M = (0, 0), (-4, 0), (-4, 1), (0, 1), (0, 4), (4, 0), (0, -4), (-1, -4), (-1, 0)
assert {H, N, U, E, T, Fv, J, P, M} <= {(x, y) for a, b, c, d in D for x in (a, c) for y in (b, d)}
# 2. куски решения в кирпичах
assert (S(N, H, E, U), S(H, Fv, T), S(N, U, E, T, Fv)) == (4, 8, 12)
assert (S(P, H, Fv), S(P, H, T), S(P, Fv, T)) == (8, 2, 18)
znak = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
assert znak(P, Fv, H) > 0 and znak(Fv, T, H) > 0 and znak(T, P, H) > 0            # H строго внутри PFT
# обход вычитанием: прямоугольник 5 × 8, двух вершин которого на чертеже нет
assert 5 * 8 - S((-1, 4), T, P) - S((4, 4), T, Fv) - S((4, -4), P, Fv) == 18
# 3. единственность: стороны детали s < d по сетке 1/4 см
C = [(F(i, 4), F(j, 4)) for i in range(1, 241) for j in range(i + 1, 241)]
assert [d + otv(d, d, d, d) for d in C if d[1] == 4 * d[0] and 2 * sum(d) == 70] == [(7, 28, 588, 882)]
# 4. лишних данных нет: без периметра, без «вчетверо», без равенства деталей
assert len({otv(d, d, d, d) for d in C if d[1] == 4 * d[0]}) > 1
assert len({otv(d, d, d, d) for d in C if 2 * sum(d) == 70}) > 1
assert len({otv((F(7), F(28)), d, d, d) for d in C if d[1] == 4 * d[0]}) > 1
print('ok: x = 7, S(NUETF) = 588, S(PFT) = 882; решение единственно, лишних данных нет')
