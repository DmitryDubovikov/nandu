# E05: код сейфа из четырёх цифр, 1 запрещена, повторы можно, произведение 180.
from itertools import product, permutations
from collections import Counter
from math import prod

def run(digits):
    return [t for t in product(digits, repeat=4) if prod(t) == 180]

codes = run([d for d in range(10) if d != 1])
print("ответ:", len(codes))
sets = Counter(''.join(map(str, sorted(t))) for t in codes)
print("миры по составу:", dict(sorted(sets.items())))
print("5 и 4 в наборе 3,3,4,5 по месту 5:",
      {p + 1: [''.join(map(str, t)) for t in codes if sorted(t) == [3, 3, 4, 5] and t[p] == 5] for p in range(4)})
print("5 и 9 в наборе 2,2,5,9, 5 на месте 1:", [''.join(map(str, t)) for t in codes if sorted(t) == [2, 2, 5, 9] and t[0] == 5])
one = run(range(10))
print("ловушка «1 разрешена»:", len(one), dict(sorted(Counter(''.join(map(str, sorted(t))) for t in one).items())))
print("ловушка «только цифры 3 и 9 забирают множитель 3»:", sum(1 for t in codes if 6 not in t))
print("ловушка «все цифры разные»:", sum(1 for t in codes if len(set(t)) == 4))
print("ловушка «одинаковые цифры как разные»:", len(sets) * len(list(permutations(range(4)))))
