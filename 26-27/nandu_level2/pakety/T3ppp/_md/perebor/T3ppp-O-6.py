# T3ppp-O-6: театр: 20 рядов, мест 5, 8, 11, ..., выбраны ряды целиком, вместе 100 мест
from collections import Counter
from itertools import combinations
rows = [5 + 3 * i for i in range(20)]
print('самые маленькие 8 рядов:', sum(rows[:8]))
c = Counter(k for k in range(1, 9) for s in combinations(rows, k) if sum(s) == 100)
print('миры по числу рядов:', dict(c))
print('N =', sum(c.values()))
