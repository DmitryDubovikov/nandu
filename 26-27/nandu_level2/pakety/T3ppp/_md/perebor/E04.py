# E04: очки бросков 2, 5, 6 записаны подряд, бросков от 1 до 6, сумма 21.
from itertools import product, permutations
from collections import Counter

def run(maxlen, minlen=1):
    return [t for L in range(minlen, maxlen + 1) for t in product((2, 5, 6), repeat=L) if sum(t) == 21]

nums = run(6)
print("ответ:", len(nums), "разных чисел:", len({''.join(map(str, t)) for t in nums}))
print("миры по числу цифр 5:", dict(sorted(Counter(t.count(5) for t in nums).items())))
print("миры (число 5, число 6):", dict(sorted(Counter((t.count(5), t.count(6)) for t in nums).items())))
print("составы:", dict(sorted(Counter(''.join(map(str, sorted(t))) for t in nums).items())))
print("5 на месте 1, одна 5:", [''.join(map(str, t)) for t in nums if t.count(5) == 1 and t[0] == 5])
print("три 5, одна 6:", [''.join(map(str, t)) for t in nums if (t.count(5), t.count(6)) == (3, 1)])
print("три 5 без 6 по месту левой 5:", Counter(t.index(5) + 1 for t in nums if t.count(5) == 3 and 6 not in t))
print("ловушка «ровно шесть бросков»:", len(run(6, 6)))
print("ловушка «забыли, что бросков не больше шести»:", len(run(10)))  # 2 · 10 = 20, 2 · 11 = 22 ⇒ больше десяти цифр не бывает
print("ловушка «три 5 без варианта с 6»:", sum(1 for t in nums if (t.count(5), t.count(6)) != (3, 1)))
print("ловушка «все три цифры обязательно»:", sum(1 for t in nums if len(set(t)) == 3))
print("одинаковые как разные, цифры 2,2,5,6,6:", len(list(permutations(range(5)))))
