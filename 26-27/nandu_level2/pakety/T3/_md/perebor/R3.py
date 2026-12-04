# R3: две контрольные в Пн–Пт, не в соседние дни: 6, группы по первому дню 3,2,1,0.
from itertools import product
D = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт']
s = {frozenset((x, y)) for x, y in product(range(5), repeat=2) if x != y and abs(x - y) != 1}
g = {d: [] for d in range(4)}
for p in s: g[min(p)].append(max(p))
tab = {'Пн': ['Ср', 'Чт', 'Пт'], 'Вт': ['Чт', 'Пт'], 'Ср': ['Пт'], 'Чт': []}
assert {D[k]: [D[x] for x in sorted(v)] for k, v in g.items()} == tab
assert [len(tab[d]) for d in D[:4]] == [3, 2, 1, 0]
print("N =", len(s)); assert len(s) == 6
