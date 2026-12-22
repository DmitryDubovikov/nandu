# T3pp-O-6: пчелиные семьи: четвёртая цифра в три раза больше второй
from collections import Counter
L = [n for n in range(10000, 100000) if int(str(n)[3]) == 3 * int(str(n)[1])]
m = Counter((str(n)[1], str(n)[3]) for n in L)
print('группы:', dict(m))
print('N =', len(L))
assert len(L) == 3600
