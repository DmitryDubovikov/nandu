"""T2ppp-O-5: лоскут a × b, одеяло BGTW из 6 × 3 лоскутов; площади — по координатам."""
from fractions import Fraction as F


def sh(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def pryamoy(*p):
    d = lambda v, u, w: (u[0] - v[0]) * (w[0] - v[0]) + (u[1] - v[1]) * (w[1] - v[1])
    return any(d(p[i], p[i - 1], p[i - 2]) == 0 for i in range(3))


def fig(a, b):
    """(площадь EFT, площадь LEW, периметр BGTW)"""
    B, G, T, W = (0, 0), (6 * a, 0), (6 * a, 3 * b), (0, 3 * b)
    E, Fp, L = (2 * a, 0), (4 * a, 0), (0, b)
    assert sh(B, G, T, W) == 18 * a * b                                  # восемнадцать лоскутов
    if a == b: assert not pryamoy(E, Fp, T) and not pryamoy(L, E, W)     # прямого угла нет
    return sh(E, Fp, T), sh(L, E, W), 2 * (6 * a + 3 * b)


polov = [F(k, 2) for k in range(1, 121)]
assert {x for x in polov if fig(x, x)[0] == 75} == {5}
assert {fig(x, x)[1:] for x in polov if fig(x, x)[0] == 75} == {(50, 90)}
assert all(fig(x, x)[0] == 2 * x * 3 * x / 2 for x in polov)             # первая формула
assert len({fig(x, x)[1:] for x in polov}) > 1                           # без площади EFT
assert len({fig(a, b)[1:] for a in polov for b in polov if fig(a, b)[0] == 75}) > 1      # без «квадратных»
print('ok: x = 5, S(LEW) = 50, P(BGTW) = 90; решение одно, лишних данных нет')
