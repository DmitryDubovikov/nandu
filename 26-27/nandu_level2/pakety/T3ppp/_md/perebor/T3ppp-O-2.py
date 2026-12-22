# T3ppp-O-2: восемь карпов по 3, 4 или 5 кг, порядок важен, вместе 34 кг
from collections import Counter
from itertools import product
c = Counter(t.count(3) for t in product((3, 4, 5), repeat=8) if sum(t) == 34)
assert all(t.count(5) - t.count(3) == 2 for t in product((3, 4, 5), repeat=8) if sum(t) == 34)
print('миры по числу троек:', dict(sorted(c.items())))
print('N =', sum(c.values()))
