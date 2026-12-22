"""T1pp-30-1: тетради в стопках у глобуса, у вазы и у принтера. Прогон вперёд, единственность, ответы ловушек."""
N = 200
ALL = [(g, v, p) for g in range(N + 1) for v in range(N + 1 - g) for p in range(N + 1 - g - v)]

def run(x):
    """Три момента: до действий, после переноса 16 от глобуса к вазе, после 24 новых тетрадей у вазы."""
    g, v, p = x
    return x, (g - 16, v + 16, p), (g - 16, v + 16 + 24, p)

def found(cond):
    return [x for x in ALL if x[0] >= 16 and cond(*run(x))]

def solve(cond):
    r = found(cond)
    assert len(r) == 1, r
    return r[0]

twice = lambda s: s[0] == 2 * s[1]            # у глобуса вдвое больше, чем у вазы
plus34 = lambda s: s[0] + s[1] == s[2] + 34   # у глобуса и у вазы вместе на 34 больше, чем у принтера

ans = solve(lambda a, b, c: sum(b) == 170 and twice(b) and plus34(c))
assert ans == (76, 14, 80)
assert run(ans) == ((76, 14, 80), (60, 30, 80), (60, 54, 80))
assert sum(ans) == 170 and sum(run(ans)[2]) == 194
print(f'ok: единственное решение из {len(ALL)} раскладов (не больше {N} тетрадей): {ans}, моменты {run(ans)}')

traps = {
    '«всего 170» по строке момента 3': (solve(lambda a, b, c: sum(c) == 170 and twice(b) and plus34(c)), (68, 10, 68)),
    '«на 34 больше» про момент 1': (solve(lambda a, b, c: sum(b) == 170 and twice(b) and plus34(a)), (84, 18, 68)),
    '«вдвое больше» про момент 1': (solve(lambda a, b, c: sum(b) == 170 and twice(a) and plus34(c)), (60, 30, 80)),
    'ответили моментом 3': (run(ans)[2], (60, 54, 80)),
}
for k, (got, want) in traps.items():
    assert got == want != ans, (k, got)
    print('ok: ловушка', k, '→', got, 'сумма', sum(got))

# 24 прибавили к v, а не к v + 16: целых решений нет, ошибка видна сразу
assert found(lambda a, b, c: sum(b) == 170 and twice(b) and b[0] + a[1] + 24 == a[2] + 34) == []
print('ok: ловушка 24 прибавили к v, а не к v + 16 → целых решений нет')

# какая проверка ловит две ловушки, названные в решении
r = run((68, 10, 68))
assert r[1] == (52, 26, 68) and sum(r[1]) == 146 and sum(r[2]) == 170 and twice(r[1]) and plus34(r[2])
r = run((84, 18, 68))
assert sum(r[1]) == 170 and twice(r[1]) and r[2] == (68, 58, 68) and not plus34(r[2])
print('ok: первую ловит «всего» в момент 2 (146, а не 170), вторую — сравнение в момент 3 (126, а не 102)')
