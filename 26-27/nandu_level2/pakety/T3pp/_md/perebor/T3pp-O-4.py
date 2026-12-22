# T3pp-O-4: номера станций: пятизначные, 7 ровно один раз
from collections import Counter
L = [n for n in range(10000, 100000) if str(n).count('7') == 1]
m = Counter(str(n).index('7') + 1 for n in L)
print('группы:', dict(m))
print('N =', len(L))
assert len(L) == 29889
