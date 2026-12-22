# T3ppp-O-9: пять пароходов, s1 < s2 < s3 < s4 < s5, сумма 38, s1 + s2 + s5 = 21
from collections import Counter
from itertools import combinations
c = Counter(s[2] for s in combinations(range(1, 39), 5) if sum(s) == 38 and s[0] + s[1] + s[4] == 21)
print('миры по s3:', dict(sorted(c.items())))
print('N =', sum(c.values()))
