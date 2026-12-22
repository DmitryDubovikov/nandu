# T3ppp-70-2: семь мест, шарики r, b, w, g; b = r + 1; w < g
from itertools import product
from collections import Counter
V = [''.join(t) for t in product('rbwg', repeat=7)]
B = [s for s in V if s.count('b') == s.count('r') + 1]
K = [s for s in B if s.count('w') < s.count('g')]
print('N =', len(K))
print('миры по r:', sorted(Counter(s.count('r') for s in K).items()))
print('миры (r, b, w, g):')
for k, v in sorted(Counter(tuple(map(s.count, 'rbwg')) for s in K).items()): print('  ', k, v)
print('ловушки: w <= g', sum(s.count('w') <= s.count('g') for s in B),
      '; без условия w < g', len(B),
      '; r не меньше 1', sum('r' in s for s in K),
      '; все четыре цвета', sum(len(set(s)) == 4 for s in K))
