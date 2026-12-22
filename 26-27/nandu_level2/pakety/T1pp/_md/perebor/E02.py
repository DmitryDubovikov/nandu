"""Глава 2: яблоки в трёх корзинах. Прогон вперёд, единственность, ответы ловушек."""
M = 160
ALL = [(r, g, b) for r in range(10, M) for g in range(M) for b in range(12, M)]   # больше 160 нельзя: в конце вместе 120

def run(s):
    """Момент 1; 10 из красной в зелёную; 12 из синей домой."""
    r, g, b = s
    return s, (r - 10, g + 10, b), (r - 10, g + 10, b - 12)

def solve(cond):
    res = [s for s in ALL if cond(*run(s))]
    assert len(res) == 1, res
    return res[0]

twice = lambda s: s[0] == 2 * s[1]
total = lambda s: sum(s) == 120

ans = solve(lambda a, b, c: twice(b) and c[2] == 3 * a[1] and total(c))
assert ans == (60, 15, 57)
assert run(ans) == ((60, 15, 57), (50, 25, 57), (50, 25, 45))
print(f'ok: единственное решение из {len(ALL)} раскладов: {ans}, моменты {run(ans)}')

traps = {
    '«вдвое больше» по строке момента 1 (r = 2g)': (solve(lambda a, b, c: twice(a) and c[2] == 3 * a[1] and total(c)), (40, 20, 72)),
    '«втрое больше» с зелёной момента 3 (g + 10)': (solve(lambda a, b, c: twice(b) and c[2] == 3 * c[1] and total(c)), (50, 10, 72)),
    '«втрое больше» с синей момента 1 (b = 3g)': (solve(lambda a, b, c: twice(b) and a[2] == 3 * a[1] and total(c)), (64, 17, 51)),
    '«вместе 120» по строке момента 1': (solve(lambda a, b, c: twice(b) and c[2] == 3 * a[1] and total(a)), (56, 13, 51)),
    'ответили моментом 3': (run(ans)[2], (50, 25, 45)),
}
for k, (v, want) in traps.items():
    assert v == want and v != ans, (k, v)
    print('ok: ловушка', k, '→', v, '; в момент 3 вместе', sum(run(v)[2]))
