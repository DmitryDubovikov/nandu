# T3pp-O-3: перестановки 13468 от большего к меньшему, место 50
from collections import Counter
from itertools import permutations
L = sorted((int(''.join(p)) for p in permutations('13468')), reverse=True)
m = Counter(n // 10000 for n in L)
print('первые:', L[:5], 'место 50:', L[49])
assert L[49] == 48613
print('группы:', dict(m))
print('N =', len(L))
assert len(L) == 120
