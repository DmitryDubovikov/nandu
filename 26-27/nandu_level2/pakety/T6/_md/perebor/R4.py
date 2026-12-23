"""Глава 0, пример 4: парк — вход 1 при 2, беседки 2–6 по кругу; все порядки шести мест."""
from itertools import permutations
E = {frozenset(p) for p in [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 2)]}
ok = [p for p in permutations(range(1, 7)) if all(frozenset(p[i:i + 2]) in E for i in range(5))]
L = {1: [(1, 2, 3, 4, 5, 6), (1, 2, 6, 5, 4, 3)], 2: [], 3: [(3, 4, 5, 6, 2, 1)], 4: [], 5: [], 6: [(6, 5, 4, 3, 2, 1)]}
for a in L:
    g = [p for p in ok if p[0] == a]; print('начало', a, g, len(g)); assert g == L[a]
ob = [p for p in ok if p < p[::-1]]
print('строк', len(ok), 'обходов', len(ob), ob)
assert len(ok) == 4 and ob == L[1] and all(1 in (p[0], p[-1]) for p in ok)


# причины пустых групп: чего не хватает в путях, которые дальше не идут
def tup(p):
    n = [v for v in range(1, 7) if v not in p and frozenset((p[-1], v)) in E]
    return [q for v in n for q in tup(p + (v,))] if n else [p]


for a in (2, 4, 5):
    for p in tup((a,)): print('  тупик', p, 'не пройдены', sorted(set(range(1, 7)) - set(p)))
