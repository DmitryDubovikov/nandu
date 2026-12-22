# T3ppp-O-11: тетради 1..11 в двух папках, сумма в синей на 10 больше, чем в красной
from collections import Counter
from itertools import combinations
c = Counter(k for k in range(12) for r in combinations(range(1, 12), k) if (66 - sum(r)) - sum(r) == 10)
print('миры по числу тетрадей в красной:', dict(c))
print('N =', sum(c.values()))
