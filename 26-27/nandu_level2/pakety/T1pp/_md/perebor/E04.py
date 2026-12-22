"""Глава 4: овцы в трёх загонах. Прогон вперёд, единственность, ответы ловушек."""
LIM = 200
ALL = [(n, w, s) for n in range(0, LIM + 1, 3) for w in range(LIM + 1 - n) for s in range(LIM + 1 - n - w)]  # треть n — целая

def run(x):
    """Три момента: до действий, после перегона (треть северного в южный, 12 в западный), после продажи всех овец южного."""
    n, w, s = x
    b = (n - n // 3 - 12, w + 12, s + n // 3)
    return x, b, (b[0], b[1], 0)

def solve(cond):
    r = [x for x in ALL if run(x)[1][0] >= 0 and cond(*run(x))]
    assert len(r) == 1, r
    return r[0]

more = lambda a, c: c[1] == a[2] + 21      # теперь в западном на 21 больше, чем было сначала в южном

ans = solve(lambda a, b, c: sum(b) == 140 and sum(c) == 88 and more(a, c))
assert ans == (81, 34, 25)
assert run(ans) == ((81, 34, 25), (42, 46, 52), (42, 46, 0))
assert all(v > 0 for m in run(ans)[:2] for v in m)
assert all(sum(run(x)[1]) == sum(x) for x in ALL)      # перегон общего числа не меняет
print(f'ok: единственное решение из {len(ALL)} раскладов (не больше {LIM} овец, северный делится на 3): {ans}, моменты {run(ans)}')

# без любого из трёх данных ответ не единственный: лишних данных нет
for name, cond in (('всего 140', lambda a, b, c: sum(c) == 88 and more(a, c)),
                   ('всего 88', lambda a, b, c: sum(b) == 140 and more(a, c)),
                   ('на 21 больше', lambda a, b, c: sum(b) == 140 and sum(c) == 88)):
    k = sum(1 for x in ALL if run(x)[1][0] >= 0 and cond(*run(x)))
    assert k > 1
    print(f'ok: без данного «{name}» решений {k}')

# ход решения: каждое уравнение системы на ответе
n, w, s = ans
assert n + w + s == 140 and 2 * n + 3 * w == 264 and w - s == 9 and n + 2 * w == 149 and 2 * n + 4 * w == 298

assert not [x for x in ALL if sum(x) == 140 and sum(x) == 88]
print('ok: оба «всего» по одной строке n + w + s — решений нет (140 ≠ 88)')

trap = solve(lambda a, b, c: sum(b) == 140 and a[0] + a[1] == 88 and more(a, c))
assert trap == (27, 61, 52) and sum(trap) == 140
assert run(trap)[1:] == ((6, 73, 61), (6, 73, 0)) and sum(run(trap)[2]) == 79 and more(trap, run(trap)[2])
print('ok: ловушка «всего 88» по строке момента 1 (n + w = 88) →', trap, 'сумма', sum(trap), 'моменты', run(trap), '— ловит только «всего 88» в момент 3:', sum(run(trap)[2]))

zero = [x for x in ALL if run(x)[1][0] >= 0 and sum(x) == 140 and sum(run(x)[2]) == 88 and run(x)[2][1] == run(x)[1][2] + 21]
assert ans not in zero
print('ok: ловушка «сначала в южном» по строке момента 2 →', zero or 'целого решения нет')
assert run(ans)[1] != ans
print('ok: ловушка: ответили моментом 2 →', run(ans)[1], 'сумма', sum(run(ans)[1]))
