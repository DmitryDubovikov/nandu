# T3ppp-O-7: пятизначные номера с произведением цифр 540
from collections import Counter
from math import prod
c = Counter()
for n in range(10000, 100000):
    d = [int(x) for x in str(n)]
    if prod(d) == 540:
        assert d.count(5) == 1
        c[tuple(sorted(x for x in d if x % 3 == 0))] += 1
print('миры по цифрам, забравшим множители 3:', dict(c))
print('N =', sum(c.values()))
