# E11: четыре матрёшки x1 < x2 < x3 < x4, целые см, x2 + x4 = 17, сумма всех 29.
from itertools import combinations
from collections import Counter

sets = [s for s in combinations(range(1, 30), 4) if s[1] + s[3] == 17 and sum(s) == 29]
w = Counter(s[0] for s in sets)
print('N =', len(sets), '; по x1:', dict(sorted(w.items())))
for x in sorted(w):
    print('  x1 =', x, ':', [s for s in sets if s[0] == x])
R = range(1, 30)
allq = [(p, q, r, t) for p in R for r in [12 - p] if r > 0 for q in R for t in [17 - q] if t > 0]
print('ловушки: забыли x4 > x3 =', sum(1 for p, q, r, t in allq if p < q < r),
      '; забыли x2 < x3 =', sum(1 for p, q, r, t in allq if p < q and p < r < t),
      '; забыли x2 > x1 =', sum(1 for p, q, r, t in allq if p < r and q < r < t),
      '; только пары (x1, x3) =', len({(s[0], s[2]) for s in sets}))
