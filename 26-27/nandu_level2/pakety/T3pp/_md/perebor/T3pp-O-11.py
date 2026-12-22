# T3pp-O-11: браслет: восемь цифр, три 2 и пять 7
from collections import Counter
from itertools import product
L = [''.join(p) for p in product('27', repeat=8) if p.count('2') == 3]
m = Counter(s.index('2') + 1 for s in L)
print('группы:', dict(m))
print('N =', len(L))
assert len(L) == 56
