# T3ppp-O-12: код из четырёх цифр, первая 1 или 2, сумма 17
from collections import Counter
from itertools import product
c = Counter(); g = Counter()
for t in product(range(10), repeat=4):
    if t[0] in (1, 2) and sum(t) == 17:
        c[t[0]] += 1; g[t[0], t[1], t[2] + t[3]] += 1
print('группы (первая, вторая, сумма пары): строк', dict(g))
for (_, _, t), v in g.items():
    assert v == (t + 1 if t < 10 else 19 - t)
print('миры по первой цифре:', dict(c))
print('N =', sum(c.values()))
