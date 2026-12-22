# T3pp-O-5: грядки: пятизначные, цифры по возрастанию
from collections import Counter
L = [n for n in range(10000, 100000) if all(a < b for a, b in zip(str(n), str(n)[1:]))]
m = Counter(n // 10 for n in L)
print('первые:', L[:12])
print('группы:', dict(m))
print('N =', len(L))
assert len(L) == 126
