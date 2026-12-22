# R2: пять одинаковых пряников Ане, Боре, Вере, каждому хотя бы один: 6, группы по Ане 3,2,1; биекция с парами промежутков.
from itertools import product, combinations
w = [t for t in product(range(6), repeat=3) if sum(t) == 5 and min(t) >= 1]
tab = {1: [(1, 1, 3), (1, 2, 2), (1, 3, 1)], 2: [(2, 1, 2), (2, 2, 1)], 3: [(3, 1, 1)]}
g = {}
for t in sorted(w): g.setdefault(t[0], []).append(t)
assert g == tab, g
assert [len(tab[k]) for k in (1, 2, 3)] == [3, 2, 1]
# перегородки в промежутках i < j (промежуток k — между пряником k и k + 1)
par = {(i, j - i, 5 - j) for i, j in combinations(range(1, 5), 2)}
assert par == set(w) and len(par) == 6
assert (1, 3) in combinations(range(1, 5), 2) and (1, 3 - 1, 5 - 3) == (1, 2, 2)   # строка (1, 2, 2) — промежутки 1 и 3
print("N =", len(w)); assert len(w) == 6
