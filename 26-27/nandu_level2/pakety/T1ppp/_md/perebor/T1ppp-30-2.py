"""T1ppp-30-2: четыре ящика, 144 яблока; два перекладывания подряд, стало поровну.

python3 26-27/nandu_level2/pakety/T1ppp/_md/perebor/T1ppp-30-2.py
"""
S, M, K = 144, 26, 7

# Все начальные четвёрки (красный, жёлтый, зелёный, белый) с суммой 144 и все способы взять 26 яблок, включая 0
# из одного ящика; перекладывания проигрываются по условию.
ALL = []
for a in range(S + 1):
    for b in range(S + 1 - a):
        for l in range(S + 1 - a - b):
            sh = S - a - b - l
            for x1 in range(M + 1):
                x2 = M - x1
                if x1 > a or x2 > b:
                    continue
                if a - x1 == b - x2 == l + M - K == sh + K:
                    ALL.append((x1, x2, (a, b, l, sh)))


def find(cond):
    return sorted(t for x1, x2, t in ALL if cond(x1, x2, *t))


ANS = [(51, 47, 17, 29), (54, 44, 17, 29), (57, 41, 17, 29)]
ans = find(lambda x1, x2, a, b, l, sh: a > b and a % 3 == 0 and x2 >= 4)
print('возможности:', ans)
assert ans == ANS

# рамка главы 2
assert S % 4 == 0 and S // 4 == 36 and len(ALL) == M + 1
assert all(t == (36 + x1, 36 + x2, 17, 29) for x1, x2, t in ALL)

# перевод условий в ограничения на x₁ и x₂
for x1, x2, (a, b, l, sh) in ALL:
    assert (a > b) == (x1 > x2)
    assert (a % 3 == 0) == (x1 % 3 == 0)

# граница и таблица x₁
assert max(x1 for x1, x2, t in ALL if x2 >= 4) == 22
table = [(0, 26, False), (3, 23, False), (6, 20, False), (9, 17, False), (12, 14, False),
         (15, 11, True), (18, 8, True), (21, 5, True)]
assert [r[0] for r in table] == [x for x in range(0, 23) if x % 3 == 0]
assert all(x2 == M - x1 and (x1 > x2) == yes for x1, x2, yes in table)

# таблица ответа
assert [(36 + x1, 36 + x2, 17, 29) for x1, x2, yes in table if yes] == ANS

# ловушки
assert 36 - 26 == 10 and 51 + 47 + 10 + 29 == 137
assert (36 - 15, 36 - 11) == (21, 25) and 21 + 25 + 17 + 29 == 92
no4 = find(lambda x1, x2, a, b, l, sh: a > b and a % 3 == 0)
print('без «не меньше 4»:', no4)
assert sorted(set(no4) - set(ANS)) == [(60, 38, 17, 29)]
print('всё сходится')
