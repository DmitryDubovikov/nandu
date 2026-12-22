# T3ppp-O-8: пиццы на 4, 5, 6, 7, 9 кусков, каждой хотя бы одна, на 4 куска меньше четырёх, вместе 63 куска
from collections import Counter
from itertools import product
c = Counter()
for a, b, d, e, f in product(range(1, 4), range(1, 13), range(1, 11), range(1, 10), range(1, 8)):
    if 4*a + 5*b + 6*d + 7*e + 9*f == 63:
        c[a - 1] += 1
print('миры по числу лишних на 4 куска:', dict(c))
print('N =', sum(c.values()))
