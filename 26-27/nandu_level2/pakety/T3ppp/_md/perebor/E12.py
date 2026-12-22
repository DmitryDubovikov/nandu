# E12: шесть судей, у каждого 7, 8 или 9, сумма 51.
from itertools import product
from collections import Counter

worlds, sostav = Counter(), Counter()
po_poryadku = 0
for s in product((7, 8, 9), repeat=6):
    d = s.count(9) - s.count(7)
    assert sum(s) == 48 + d
    if sum(s) != 51:
        continue
    worlds[s.count(7)] += 1
    sostav[tuple(sorted(s))] += 1
    po_poryadku += 6 if s.count(9) == 3 else 1
print('N =', sum(worlds.values()), 'по числу 7:', dict(worlds))
print('составы:', dict(sostav))
print('ловушки: только без 7 =', worlds[0], '; только составы =', len(sostav),
      '; трое с 9 по порядку =', po_poryadku)
