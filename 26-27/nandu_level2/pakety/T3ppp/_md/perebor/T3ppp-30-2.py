# T3ppp-30-2: поезд из вагонов 2 дм и 3 дм за паровозом, общая длина вагонов 16 дм.
from itertools import product
from collections import Counter
good = [t for L in range(1, 17) for t in product((2, 3), repeat=L) if sum(t) == 16]
print('N =', len(good))
print('миры по числу вагонов:', sorted(Counter(len(t) for t in good).items()))
print('состав (коротких, длинных):', sorted(Counter((t.count(2), t.count(3)) for t in good).items()))
print('ловушка нужны обе длины:', sum(len(set(t)) == 2 for t in good))
print('ловушка только составы:', len({(t.count(2), t.count(3)) for t in good}))
print('ловушка два одинаковых вагона двумя порядками:', 6 * 5 + 7 * 6 + 1)
