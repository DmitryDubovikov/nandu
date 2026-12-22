"""Условия на опознание T1pp-O-1, O-2, O-3: перебор начальных чисел, прямой прогон, ловушки."""
from fractions import Fraction as F
from itertools import product


def valid(rows):
    """Во всех моментах целые неотрицательные количества."""
    return all(v >= 0 and F(v).denominator == 1 for r in rows for v in r)


def show(name, sol, rows):
    print(f'{name}: единственное решение {sol}; моменты', [tuple(map(int, r)) for r in rows])


# O-1: леденцы (большой, средний, маленький)
def fish(b, m, s):
    rows = [(b, m, s)]
    for db, dm, ds in ((-8, 8, 0), (0, 0, 10), (0, -6, 6), (0, 0, -5)):
        b, m, s = b + db, m + dm, s + ds
        rows.append((b, m, s))
    return rows


sols = [x for x in product(range(101), repeat=3) if fish(*x)[-1] == (20, 23, 19) and valid(fish(*x))]
assert sols == [(28, 21, 8)], sols
rows = fish(*sols[0])
b, m, s = sols[0]
assert rows == [(b, m, s), (b - 8, m + 8, s), (b - 8, m + 8, s + 10), (b - 8, m + 2, s + 16), (b - 8, m + 2, s + 11)]
after = [k for k in range(1, 5) if rows[k][2] > rows[k][1]]
assert after == [3], after
show('O-1', sols[0], rows)
print('  маленький > средний после действия', after)


# O-2: деньги (еда, билеты, подарки)
def money(f, t, g):
    return [(f, t, g), (f + 50, t - 50, g), (f + 50, t - 50, g - 35), (f - 20, t - 50, g - 35)]


def money_ok(r):
    return r[1][0] == r[1][1] and r[2][2] == r[2][0] - 20 and r[3][2] == 2 * r[3][0]


# пары (f, g) отсеиваем уравнением момента 3, для оставшихся перебираем все t до 400
sols = [(f, t, g) for f in range(301) for g in range(301) if g - 35 == f + 50 - 20
        for t in range(401) if money_ok(money(f, t, g)) and valid(money(f, t, g))]
assert sols == [(70, 170, 135)], sols
show('O-2', sols[0], money(*sols[0]))


# O-3: покупатели (книжный, игрушечный, спортивный); base — от чего берут треть
def ship(t, m, b, base=lambda m: m + 9):
    x = F(base(m), 3)
    r3 = (t - 9, m + 9 - x, b + x)
    return [(t, m, b), (t - 9, m + 9, b), r3, (r3[0], r3[1], r3[2] / 2)]


# книжный отдел не зависит от двух других: t − 9 = 28
T = [t for t in range(1001) if t - 9 == 28]
assert T == [37]


def ship_all(**kw):
    return [(t, m, b) for t in T for m in range(201) for b in range(201)
            if ship(t, m, b, **kw)[-1] == (28, 36, 25) and valid(ship(t, m, b, **kw))]


sols = ship_all()
assert sols == [(37, 45, 32)], sols
show('O-3', sols[0], ship(*sols[0]))
print('  ловушка «треть от m»:', ship_all(base=lambda m: m))
