"""E14: пары двузначных чисел (Марта, Хуго), произведение делится на 10."""
D = range(10, 100)
good = [(m, h) for m in D for h in D if m * h % 10 == 0]
print("N =", len(good))
groups = [[z for z in range(10) if x * z % 10 == 0] for x in range(10)]
for x, g in enumerate(groups):
    print("последняя цифра Марты", x, ":", g, [x * z for z in g], len(g))
last = {(m % 10, h % 10) for m, h in good}
first = {(m // 10, h // 10) for m, h in good}
print("N(пар последних цифр) =", len(last), "N(пар первых цифр) =", len(first))
assert len(last) == sum(map(len, groups)) and len(last) * len(first) == len(good)
print("Марта 15, Хуго 20–29:", [(h, 15 * h, 15 * h % 10 == 0) for h in range(20, 30)])
print("ловушка, хотя бы одно число на 0:", sum(m % 10 == 0 or h % 10 == 0 for m, h in good))
twice = sum(2 if m % 10 == 0 and h % 10 == 0 else 1 for m, h in good)
print("ловушка, (0, 0) дважды:", twice)
print("ловушка, 0 на первом месте:", sum(m * h % 10 == 0 for m in range(100) for h in range(100)))
