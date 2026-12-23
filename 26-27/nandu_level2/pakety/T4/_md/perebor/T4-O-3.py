"""T4-O-3: раковина улитки. Перебор прямо по условию: все пятёрки цифр, проверка каждой суммы."""
from itertools import product


def solve(lo, hi, distinct=True):
    r = []
    for d in product(range(lo, hi + 1), repeat=5):
        if distinct and len(set(d)) < 5:
            continue
        if all(d[i] == d[i - 1] + d[i - 2] for i in (2, 3, 4)):
            r.append(d)
    return r


S = solve(1, 9)
print('заполнения (d1..d5):', S)
assert S == [(1, 2, 3, 5, 8), (2, 1, 3, 4, 7), (3, 1, 4, 5, 9)]
w = {b: sum(d[1] == b for d in S) for b in range(1, 10)}
print('по мирам d2:', w)
assert w[1] == 2 and w[2] == 1 and sum(w.values()) == 3
assert solve(0, 9) == S                              # цифра 0 ничего не добавила бы: она даёт повтор

# строки списка: наименьшая d1, отличная от d2
rows = []
for b in range(1, 10):
    a = min(x for x in range(1, 10) if x != b)
    f = [a, b]
    while len(f) < 5:
        f.append(f[-1] + f[-2])
    rows.append((b, a, *f[2:], f[4] <= 9))
print('список:', rows[:4])
assert rows[:4] == [(1, 2, 3, 4, 7, True), (2, 1, 3, 5, 8, True), (3, 1, 4, 7, 11, False), (4, 1, 5, 9, 14, False)]
assert not any(r[-1] for r in rows[2:])              # при d2 = 3 и больше граница нарушена всегда
assert rows[2][4] - rows[1][4] == rows[3][4] - rows[2][4] == 3

# первая формула: d5 = 2 d1 + 3 d2 и граница задают ровно те же заполнения
for a, b in product(range(1, 10), repeat=2):
    assert (a + b) + (b + (a + b)) == 2 * a + 3 * b
F = [(a, b) for a, b in product(range(1, 10), repeat=2)
     if a != b and 2 * a + 3 * b <= 9 and len({a, b, a + b, a + 2 * b, 2 * a + 3 * b}) == 5]
assert F == [d[:2] for d in S]
print('пар (d1, d2) без приёма:', 9 * 8)
print('OK')
