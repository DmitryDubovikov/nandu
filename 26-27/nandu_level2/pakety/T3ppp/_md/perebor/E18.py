# E18: нитки бус. а) 9 бусин r, b: r = b + 5; б) 4 бусины r, b, g, w: r = b, g < w. Нитку читают от узелка.
from itertools import product
from collections import Counter
L = [s for s in product('rb', repeat=9) if s.count('r') == s.count('b') + 5]
assert {(s.count('r'), s.count('b')) for s in L} == {(7, 2)}
gr = Counter(s.index('b') + 1 for s in L)
assert [gr[i] for i in range(1, 9)] == [8, 7, 6, 5, 4, 3, 2, 1]
print('а) N =', len(L)); assert len(L) == 36
A = list(product('rbgw', repeat=4))
S = [s for s in A if s.count('r') == s.count('b') and s.count('g') < s.count('w')]
w = Counter((s.count('r'), s.count('g')) for s in S)
print('б) N =', len(S), 'миры (r, g):', dict(w))
assert len(S) == 17 and w == {(0, 0): 1, (0, 1): 4, (1, 0): 12}
assert Counter(s.index('r') + 1 for s in S if 'r' in s) == {1: 3, 2: 3, 3: 3, 4: 3}
t1 = sum(1 for s in product('rb', repeat=9) if s.count('r') == 5)
t2 = len(S) + sum(1 for s in A if s.count('r') == s.count('b') == 2)
t3 = sum(1 for s in S if 'r' in s)
print('ловушки:', t1, t2, t3); assert (t1, t2, t3) == (126, 23, 12)
