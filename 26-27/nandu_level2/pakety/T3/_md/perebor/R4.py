# R4: яблоки ≥ 1, груши ≥ яблоки + 2, всего ≤ 9: 12, группы по числу яблок 6,4,2,0.
w = [(x, y) for x in range(10) for y in range(10) if x >= 1 and y >= x + 2 and x + y <= 9]
g = {x: [] for x in range(1, 5)}
for x, y in w: g.setdefault(x, []).append(y)
tab = {1: [3, 4, 5, 6, 7, 8], 2: [4, 5, 6, 7], 3: [5, 6], 4: []}
assert g == tab, g
assert [len(tab[k]) for k in (1, 2, 3, 4)] == [6, 4, 2, 0]
print("N =", len(w)); assert len(w) == 12
