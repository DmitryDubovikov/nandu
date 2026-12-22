"""Глава 1: 150 книг на трёх полках. Прогон вперёд, единственность, ответы ловушек."""
ALL = [(t, m, 150 - t - m) for t in range(151) for m in range(151 - t)]

def run(s):
    """Три момента: до действий, после 12 (верхняя → средняя), после 15 (средняя → нижняя)."""
    t, m, b = s
    s2 = (t - 12, m + 12, b)
    s3 = (s2[0], s2[1] - 15, s2[2] + 15)
    return s, s2, s3

def solve(cond):
    r = [s for s in ALL if min(map(min, run(s))) >= 0 and cond(*run(s))]
    assert len(r) == 1, r
    return r[0]

more = lambda s: s[2] - s[0] == 27      # на нижней на 27 больше, чем на верхней
same = lambda s: s[1] == s[2]           # на средней и нижней поровну

ans = solve(lambda a, b, c: more(b) and same(c))
assert ans == (34, 67, 49)
assert run(ans) == ((34, 67, 49), (22, 79, 49), (22, 64, 64))
assert all(sum(s) == 150 for s in run(ans))
print(f'ok: единственное решение из {len(ALL)} раскладов: {ans}, моменты {run(ans)}')

traps = {
    '«поровну» про момент 1': solve(lambda a, b, c: more(b) and same(a)),
    '«на 27 больше» про момент 1': solve(lambda a, b, c: more(a) and same(c)),
    'оба «теперь» про момент 1': solve(lambda a, b, c: more(a) and same(a)),
    '15 вычли из m, а не из m + 12': solve(lambda a, b, c: more(b) and a[1] - 15 == a[2] + 15),
    '«на 27 больше» наоборот': solve(lambda a, b, c: b[0] - b[2] == 27 and same(c)),
    'ответили моментом 3': run(ans)[2],
}
assert traps['«поровну» про момент 1'] == (40, 55, 55)
assert all(v != ans for v in traps.values())
for k, v in traps.items():
    print('ok: ловушка', k, '→', v, 'сумма', sum(v))
