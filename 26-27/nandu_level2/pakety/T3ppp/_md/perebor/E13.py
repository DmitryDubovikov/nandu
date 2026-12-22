# E13: номера билетов из пяти цифр 3, 4, 8 (повторы можно), кратные 9.
from itertools import product, permutations
from collections import Counter

nums = [t for t in product((3, 4, 8), repeat=5) if int(''.join(map(str, t))) % 9 == 0]
print("ответ:", len(nums))
print("миры по сумме цифр:", dict(sorted(Counter(sum(t) for t in nums).items())))
print("составы:", dict(sorted(Counter(''.join(map(str, sorted(t))) for t in nums).items())))
for s in (18, 27, 36):
    w = [''.join(map(str, t)) for t in nums if sum(t) == s]
    print(s, w if len(w) <= 10 else [x for x in w if x[0] == '3' ])
print("таблицы: N8 | мест | остаётся | границы 3 и 4 | есть решение")
for s in (18, 27, 36):
    for n8 in range(6):
        m, r = 5 - n8, s - 8 * n8
        print(s, n8, m, r, (3 * m, 4 * m), 3 * m <= r <= 4 * m)
print("ловушка «все три цифры обязательно»:", sum(1 for t in nums if len(set(t)) == 3))
print("ловушка «кратна 3 вместо 9»:", sum(1 for t in product((3, 4, 8), repeat=5) if sum(t) % 3 == 0))
print("ловушка «сумма только 18»:", sum(1 for t in nums if sum(t) == 18),
      "«без 36»:", sum(1 for t in nums if sum(t) != 36))
print("ловушка «одинаковые цифры как разные» в мире 27:", len(list(permutations(range(5)))))
