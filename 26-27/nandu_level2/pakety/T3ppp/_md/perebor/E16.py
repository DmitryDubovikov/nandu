# E16: номера от 100 до 599, сумма цифр 13.
from collections import Counter
S = lambda n: sum(map(int, str(n)))
ok = [n for n in range(100, 600) if S(n) == 13]
print("ответ:", len(ok), "по первой цифре:", dict(Counter(n // 100 for n in ok)))
for f in range(1, 6):
    print(f, "t =", 13 - f, [n for n in ok if n // 100 == f])
for t in range(19):
    p = sum(a + b == t for a in range(10) for b in range(10))
    assert p == (t + 1 if t <= 9 else 19 - t)
print("формулы t + 1 и 19 - t верны для t от 0 до 18")
print("ловушка «везде t + 1»:", sum(13 - f + 1 for f in range(1, 6)))
print("ловушка «без нулей»:", sum("0" not in str(n) for n in ok))
print("ловушка «цифры 2 и 3 разные»:", sum(n // 10 % 10 != n % 10 for n in ok))
print("ловушка «порядок не важен»:", len({(n // 100, tuple(sorted((n // 10 % 10, n % 10)))) for n in ok}))
