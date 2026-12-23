"""Глава 0, пример 2: четыре попарно касающихся кружка, четыре цвета; строка — цвета кружков 1, 2, 3."""
from itertools import product
W = 'КСЗЖ'
ok = [''.join(c) for c in product(W, repeat=4) if len(set(c)) == 4]
G = {a: [c[:3] for c in ok if c[3] == a] for a in W}
for a in W: print('кружок 4', a, G[a], len(G[a])); assert len(G[a]) == 6
assert G['К'] == 'СЗЖ СЖЗ ЗСЖ ЗЖС ЖСЗ ЖЗС'.split()
assert G['С'] == 'КЗЖ КЖЗ ЗКЖ ЗЖК ЖКЗ ЖЗК'.split()
for a in 'СЗЖ': assert {r.replace(a, 'К') for r in G['К']} == set(G[a])   # «вместо a стоит К»
print('N =', len(ok)); assert len(ok) == 24 == 4 * 6
