# T3ppp-O-6: верёвка 30 м разрезана на пять кусков разной целой длины, порядок не важен
from collections import Counter
from itertools import combinations
for x in range(1, 6):
    print('x1 =', x, 'наименьшая сумма', sum(range(x, x + 5)))
sets = [s for s in combinations(range(1, 31), 5) if sum(s) == 30]
print('миры по самому короткому куску:', dict(sorted(Counter(s[0] for s in sets).items())))
print('N =', len(sets))
