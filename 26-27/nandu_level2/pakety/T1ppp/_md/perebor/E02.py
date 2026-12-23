"""Глава 2 учебника Т1‴: три аквариума, 81 рыбка, из большого пересадили 10, стало поровну.

python3 26-27/nandu_level2/pakety/T1ppp/_md/perebor/E02.py
"""
S, M = 81, 10
# все начальные тройки (большой, красный, синий) с суммой 81 и все раскладки 10 рыбок, включая 0
ALL = []
for b in range(S + 1):
    for r in range(S + 1 - b):
        s = S - b - r
        for x2 in range(M + 1):
            x3 = M - x2
            if b >= M and b - M == r + x2 == s + x3:
                ALL.append((x2, x3, (b, r, s)))


def find(cond):
    return [t for x2, x3, t in ALL if cond(x2, x3, *t)]


ans = find(lambda x2, x3, b, r, s: x2 >= 1 and x3 >= 1 and r > s and s % 2 == 1)
print('возможности:', ans)
assert sorted(ans) == [(37, 23, 21), (37, 25, 19)]

# рамка: конец 27 в каждом, N₁ = 37, N₂ = 27 − x₂, N₃ = 27 − x₃
assert S // 3 == 27 and S % 3 == 0 and len(ALL) == M + 1
assert all(t == (37, 27 - x2, 27 - x3) for x2, x3, t in ALL)

# ограничения: перевод условий на N в условия на x верен для каждой раскладки
for x2, x3, (b, r, s) in ALL:
    assert (r > s) == (x2 < x3)
    assert (s % 2 == 1) == (x3 % 2 == 0)

# таблица x₂ и «при x₂ = 5 и больше x₂ не меньше x₃»
for x2, x3, less, even in [(1, 9, True, False), (2, 8, True, True), (3, 7, True, False),
                           (4, 6, True, True), (5, 5, False, None)]:
    assert x3 == M - x2 and (x2 < x3) == less
    assert even is None or (x3 % 2 == 0) == even
assert all(x2 >= M - x2 for x2 in range(5, M + 1))

# таблица сборки
for x2, x3, n2, n3 in [(2, 8, 25, 19), (4, 6, 23, 21)]:
    assert (n2, n3) == (27 - x2, 27 - x3) and (37, n2, n3) in ans

# ловушки
assert (27 + 2, 27 + 8) == (29, 35) and 37 + 29 + 35 == 101
more_red = [t for x2, x3, t in ALL if x2 >= 1 and x3 >= 1 and x2 > x3 and x3 % 2 == 0]
odd_x3 = [t for x2, x3, t in ALL if x2 >= 1 and x3 >= 1 and x2 < x3 and x3 % 2 == 1]
print('в красный больше:', more_red, '| x₃ нечётное:', odd_x3)
assert sorted(more_red) == [(37, 19, 25), (37, 21, 23)]
assert sorted(odd_x3) == [(37, 24, 20), (37, 26, 18)]
print('всё сходится')
