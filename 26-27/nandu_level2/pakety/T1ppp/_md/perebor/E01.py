"""Глава 1, стеллаж: верх 8, 11, 7, x; в каждой из 4 секций поровну; верх = 2 · низ; на каждом месте >= 1."""
UP = (8, 11, 7)
R = range(1, 81)

# полный перебор всех восьми мест, без уравнения: x и четыре нижних числа
sol = []
for x in R:
    up = UP + (x,)
    for l1 in R:
        for l2 in R:
            if up[1] + l2 != up[0] + l1:
                continue
            for l3 in R:
                if up[2] + l3 != up[0] + l1:
                    continue
                for l4 in R:
                    low = (l1, l2, l3, l4)
                    if x + l4 == up[0] + l1 and sum(up) == 2 * sum(low):
                        sol.append((up[0] + l1, x, low))
print("решения (S, x, низ):", sol)
assert sol == [(12, 6, (4, 1, 5, 6)), (15, 14, (7, 4, 8, 1))]

# уравнение (*) равносильно «по секциям = по полкам» (без условия о положительности)
B = [(S, x) for S in range(1, 500) for x in range(1, 500)]
eq = [(S, x) for S, x in B if 8 * S == 3 * (26 + x)]
assert eq == [(S, x) for S, x in B if 26 + x == 2 * (4 * S - (26 + x))]
assert [(S, x) for S, x in eq if S >= 12 and x <= S - 1] == [(12, 6), (15, 14)]

# границы S
assert min(S for S in range(1, 500) if all(S - u >= 1 for u in UP)) == 12
assert all(3 * (26 + S - 1) == 75 + 3 * S for S in range(1, 500))
assert max(S for S in range(1, 500) if 8 * S <= 75 + 3 * S) == 15

# таблица значений S
tabl = [(S, 8 * S, 8 * S % 3) for S in range(12, 16)]
print(tabl)
assert tabl == [(12, 96, 0), (13, 104, 2), (14, 112, 1), (15, 120, 0)]
assert (96 // 3, 120 // 3) == (32, 40)

# таблицы миров
for S, x, low, su, sl in [(12, 6, (4, 1, 5, 6), 32, 16), (15, 14, (7, 4, 8, 1), 40, 20)]:
    up = UP + (x,)
    assert tuple(S - u for u in up) == low and min(low) >= 1
    assert (sum(up), sum(low)) == (su, sl) and su == 2 * sl

# ловушка 1: не потребовали книгу внизу в секции 4
extra = [(S, x, S - x) for S, x in eq if S >= 12 and x > S - 1]
print("лишние:", extra[:3])
assert extra[:2] == [(18, 22, -4), (21, 30, -9)]
# ловушка 2: низ = 2 · верх
rev = [(S, x) for S, x in B if 4 * S == 3 * (26 + x) and S >= 12 and x <= S - 1]
print("наоборот:", len(rev), rev[0], rev[-1])
assert len(rev) == 19 and rev[0] == (21, 2) and rev[-1][0] < 400
print("OK")
