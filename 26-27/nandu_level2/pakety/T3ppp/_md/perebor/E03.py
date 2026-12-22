# E03: кубы с рёбрами 1..10, башня из четырёх кубов, каждый меньше куба под ним, высота 22.
from itertools import combinations, combinations_with_replacement
from collections import Counter

sets = [s for s in combinations(range(1, 11), 4) if sum(s) == 22]
w = Counter(s[0] for s in sets)
w2 = Counter(s[:2] for s in sets)
print('N =', len(sets), '; по x1:', dict(sorted(w.items())))
for key in sorted(w2):
    print('  x1, x2 =', key, ':', [s[2:] for s in sets if s[:2] == key])
print('наименьшие суммы при x1 = 1..5:', [sum(range(x, x + 4)) for x in range(1, 6)])
print('ловушки: рёбра больше 10 разрешены =', sum(1 for s in combinations(range(1, 23), 4) if sum(s) == 22),
      '; одинаковые рёбра разрешены =', sum(1 for s in combinations_with_replacement(range(1, 11), 4) if sum(s) == 22),
      '; кубы в любом порядке =', 24 * len(sets),
      '; без x1 = 4 =', len(sets) - w[4])
