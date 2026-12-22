# E10: ряд из шести цифр 1, 2, 7 (штампы), сумма 20.
from itertools import product, combinations
from collections import Counter
from math import factorial

rows = [s for s in product((1, 2, 7), repeat=6) if sum(s) == 20]
print('N =', len(rows), 'составы:', dict(Counter(tuple(sorted(s)) for s in rows)))
m7 = {tuple(i for i in range(6) if s[i] == 7) for s in rows}
print('N(мест для двух 7) =', len(m7))
print('7 на местах 1 и 2:', sorted((''.join(map(str, s)) for s in rows if s[:2] == (7, 7)), reverse=True))
n = len(list(combinations(range(6), 2)))
print('ловушки: разные цифры =', factorial(6), '; места 2 из шести =', n * n, '; сложить =', len(m7) + 6)
