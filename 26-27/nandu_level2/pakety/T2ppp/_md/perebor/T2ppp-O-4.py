"""T2ppp-O-4: дощечка a × b, прямоугольник BKRU из 5 × 3 дощечек; площади — по координатам."""
from fractions import Fraction as F


def sh(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def otv(a, b):
    B, K, R, U = (0, 0), (5 * a, 0), (5 * a, 3 * b), (0, 3 * b)
    Fp, M, T = (5 * a, b), (2 * a, 3 * b), (0, 2 * b)
    assert sh(B, K, R, U) == 15 * a * b                              # пятнадцать дощечек
    s = sh(B, K, R, U) - sh(B, K, Fp) - sh(Fp, R, M) - sh(M, U, T)
    assert s == sh(B, Fp, M, T)                                      # первая формула
    assert sh(B, K, R, M, T) == sh(B, K, R, U) - sh(M, U, T)
    return sh(B, Fp, M, T), sh(B, K, R, M, T)


polov = [F(k, 2) for k in range(1, 41)]
assert otv(6, 4) == (204, 336) and otv(4, 6) == (204, 336)           # как ни положи дощечку, ответы те же
assert len({otv(6, b) for b in polov}) > 1 and len({otv(a, 4) for a in polov}) > 1      # без одной стороны
print('ok: S(BFMT) = 204, S(BKRMT) = 336; решение одно, лишних данных нет')
