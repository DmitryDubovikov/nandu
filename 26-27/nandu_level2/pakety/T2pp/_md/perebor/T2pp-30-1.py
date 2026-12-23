"""T2pp-30-1: точки в координатах, все данные, промежуточные площади и ответы; ответ один на многих фигурах; лишних данных нет."""
from fractions import Fraction as F
from itertools import product


def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def mezhdu(a, b, t):
    return tuple(F(a[i]) + t * (F(b[i]) - a[i]) for i in (0, 1))


def otn(a, b, c, d):
    """ab : cd для отрезков на параллельных прямых."""
    i = 0 if d[0] != c[0] else 1
    return abs(F(b[i] - a[i]) / (d[i] - c[i]))


def otvety(U, V, W, ua=F(1, 4), cv=F(3, 7), wb=F(3, 5)):
    """ua = UA : UV, cv = CV : AV, wb = WB : WV; площади приведены к S(ABC) = 24."""
    A = mezhdu(U, V, ua); C = mezhdu(V, A, cv); B = mezhdu(W, V, wb)
    k = 24 / S(A, B, C)
    s = lambda *p: k * S(*p)
    return dict(ACBW=s(A, C, B, W), UVW=s(U, V, W), UBW=s(U, B, W)), dict(
        ABC=s(A, B, C), BCV=s(B, C, V), ABV=s(A, B, V), ABW=s(A, B, W), AVW=s(A, V, W), UAW=s(U, A, W)), (A, B, C)


VERNO = dict(ACBW=87, UVW=140, UBW=84)
KUSKI = dict(ABC=24, BCV=18, ABV=42, ABW=63, AVW=105, UAW=35)
n = 0
for vx, wx, wy in product(range(4, 25, 4), range(-9, 34, 3), range(1, 20, 3)):
    U, V, W = (0, 0), (vx, 0), (wx, wy)
    o, m, (A, B, C) = otvety(U, V, W)
    assert otn(C, V, A, V) == F(3, 7) and 2 * otn(W, B, W, V) == 3 * otn(B, V, W, V) and otn(A, V, U, A) == 3
    assert o == VERNO and m == KUSKI
    n += 1
print('ok: данные выполнены, а) 87, б) 140, в) 84 на', n, 'разных фигурах')

# единственность в общем виде: ua, cv, wb заданы условием однозначно; каждое данное нужно — без него ответы меняются
f = ((0, 0), (20, 0), (2, 11))
assert otvety(*f, ua=F(1, 3))[0] != VERNO and otvety(*f, cv=F(1, 2))[0] != VERNO and otvety(*f, wb=F(1, 2))[0] != VERNO
print('ok: каждое сравнение отрезков нужно')
