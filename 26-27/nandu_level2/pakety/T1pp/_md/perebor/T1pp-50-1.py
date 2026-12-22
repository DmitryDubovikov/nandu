"""T1pp-50-1: тыквы на трёх телегах. Прогон вперёд, единственность, ответы ловушек."""
from fractions import Fraction as F
from itertools import product
R = [(l, m, r) for m, r in product(range(301), repeat=2) for l in range(0, 301, 3) if l == 3 * m]
ALL_N = 301 ** 3   # все раскладки до 300 на телеге; остались те, где на левой втрое больше


def run(s, moved=lambda l: F(l - 45, 3)):
    l, m, r = s
    x = moved(l)
    return s, (l - 45, m, r), (l - 45 - x, m, r + x)


def whole(ms):
    return all(v >= 0 and F(v).denominator == 1 for s in ms for v in s)


def good(ms, total=1):
    """total — номер момента (с 0), в котором всего 210."""
    return sum(ms[total]) == 210 and ms[2][2] == 2 * ms[2][1]


def one(sol):
    assert len(sol) == 1, sol
    return sol[0]


ans = one([s for s in R if whole(run(s)) and good(run(s))])
assert ans == (144, 48, 63)
assert [s for s in R if good(run(s))] == [ans]      # и без требования целости
ms = [tuple(map(int, s)) for s in run(ans)]
assert ms == [(144, 48, 63), (99, 48, 63), (66, 48, 96)]
assert ms[0][0] == 3 * ms[0][1] and sum(ms[1]) == sum(ms[2]) == 210 and sum(ms[0]) == 255
assert ms[1][0] - ms[2][0] == 33
print(f'ok: единственное решение среди {ALL_N} раскладов: {ans}, моменты {ms}, переложили 33')

traps = {
    '«всего 210» по строке момента 1': (one([s for s in R if whole(run(s)) and good(run(s), 0)]), (117, 39, 54)),
    'треть от 3m (момент 1)': (one([s for s in R if good(run(s, lambda l: F(l, 3)))]), (153, 51, 51)),
    'ответили моментом 3': (ms[2], (66, 48, 96)),
}
for k, (v, want) in traps.items():
    assert v == want != ans
    print('ok: ловушка', k, '→', v)
assert not [s for s in R if sum(run(s)[1]) == 210 and s[2] == 2 * s[1]]
print('ok: r = 2m (сравнение по моменту 1) — целых решений нет')
