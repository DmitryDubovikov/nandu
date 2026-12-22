# T3pp-O-8: робот: трёхзначные из 1, 4, 5, 6, 9, делятся на 3
from collections import Counter
L = [n for n in range(100, 1000) if set(str(n)) <= set('14569') and n % 3 == 0]
m = Counter(tuple(sorted(int(d) % 3 for d in str(n))) for n in L)
print('первые:', L[:5])
print('группы:', dict(m))
print('N =', len(L))
assert len(L) == 41
