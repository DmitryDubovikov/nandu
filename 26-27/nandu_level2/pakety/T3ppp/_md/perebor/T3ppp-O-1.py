# T3ppp-O-1: грибники: не меньше двух, у каждого не меньше 2 грибов, все числа разные, сумма 27; запись по возрастанию
from collections import Counter
from itertools import combinations
c = Counter(k for k in range(2, 8) for s in combinations(range(2, 28), k) if sum(s) == 27)
print('самые маленькие суммы:', {k: sum(range(2, 2 + k)) for k in range(2, 8)})
print('миры по числу грибников:', dict(c))
print('N =', sum(c.values()))
