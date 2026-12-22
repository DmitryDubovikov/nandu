# T3ppp-70-1: коды из цифр 1, 6, 8, не больше пяти цифр, число делится на 9
from itertools import product
from collections import Counter
D = (1, 6, 8)
def kody(maxlen):
    return [t for l in range(1, maxlen + 1) for t in product(D, repeat=l) if int(''.join(map(str, t))) % 9 == 0]
K = kody(5)
print('N =', len(K))
print('по суммам:', sorted(Counter(map(sum, K)).items()))
print('миры (S, N1, N6, N8):')
for k, v in sorted(Counter((sum(t), t.count(1), t.count(6), t.count(8)) for t in K).items()): print('  ', k, v)
print('ловушки: только пятизначные', sum(len(t) == 5 for t in K),
      '; все три цифры', sum(len(set(t)) == 3 for t in K),
      '; только сумма 9', sum(sum(t) == 9 for t in K))
