"""Глава 3: 200 бусин в трёх шкатулках. Прогон вперёд, единственность, ответы ловушек."""
from fractions import Fraction as F
ALL = [(m, g, 200 - m - g) for m in range(201) for g in range(201 - m)]


def run(s, gone=lambda w: (w + 10) * F(1, 3)):
    """Три момента (металлическая, стеклянная, деревянная); gone — сколько переложили во втором действии."""
    m, g, w = s
    x = gone(w)
    return s, (m - 10, g, w + 10), (m - 10, g + x, w + 10 - x)


def good(r):
    return all(v >= 0 and F(v).denominator == 1 for s in r for v in s)


def now(r, part=F(3, 4)):
    a, _, c = r
    return c[2] == a[2] * part and c[0] == c[1] + 12


def one(sol):
    assert len(sol) == 1, sol
    return sol[0]


ans = one([s for s in ALL if good(run(s)) and now(run(s))])
assert ans == (86, 34, 80)
# и без требования целости переложенного решение то же
assert [s for s in ALL if now(run(s))] == [ans]
assert run(ans) == ((86, 34, 80), (76, 34, 90), (76, 64, 60))
assert all(sum(s) == 200 for s in run(ans))
print(f'ok: единственное решение из {len(ALL)} раскладов: {ans}, моменты', [tuple(map(int, s)) for s in run(ans)])

third_w = lambda w: w * F(1, 3)
traps = {
    'треть от w (момент 1)': one([s for s in ALL if good(run(s, third_w)) and now(run(s, third_w))]),
    'отдающему записали ушедшее (w + 10) · 1/3': one(
        [s for s in ALL if (s[2] + 10) * F(1, 3) == s[2] * F(3, 4) and s[0] - 10 == s[1] + (s[2] + 10) * F(1, 3) + 12]),
    'ответили моментом 3': tuple(map(int, run(ans)[2])),
}
assert traps['треть от w (момент 1)'] == (71, 9, 120)
assert 120 + 10 == 130 and 130 % 3 != 0          # в момент 2 треть деревянной не целая
assert all(v != ans and sum(v) == 200 for v in traps.values())
for k, v in traps.items():
    print('ok: ловушка', k, '→', v, 'сумма', sum(v))
# 3/4 от момента 2 вместо момента 1: (w + 10) · 2/3 = (w + 10) · 3/4 решений не имеет
assert not [w for w in range(201) if (w + 10) * F(2, 3) == (w + 10) * F(3, 4)]
print('ok: 3/4 от w + 10 — решений нет')
