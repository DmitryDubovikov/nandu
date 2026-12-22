# T3ppp-O-4: звезда 17, шишка 4, колокольчик 3 песо, вместе 120; любого вида может не быть
from collections import Counter
from math import gcd
assert gcd(17, 4, 3, 120) == 1
P = [(s, k, b) for s in range(121) for k in range(121) for b in range(121) if 17 * s + 4 * k + 3 * b == 120]
c = Counter(s for s, k, b in P)
for s in range(9):
    print('звёзд', s, 'осталось', 120 - 17 * s, 'покупок', c[s])
# строки списка: пример (шишек, колокольчиков) для каждого числа звёзд
for t in [(0, 0, 40), (1, 1, 33), (2, 2, 26), (3, 0, 23), (4, 1, 16), (5, 2, 9), (6, 0, 6)]:
    assert t in P
assert sorted(c) == list(range(7))
assert max(k for s, k, b in P) == 30 and max(b for s, k, b in P) == 40
print('N =', len(P))
