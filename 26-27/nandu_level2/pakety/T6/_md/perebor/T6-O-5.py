# T6-O-5: конь на доске 3 × 3, обходы восьми крайних клеток. Полный перебор 8! порядков.
from itertools import permutations
pos = {3 * r + c + 1: (r, c) for r in range(3) for c in range(3)}
adj = {a: [b for b in pos if sorted((abs(pos[a][0] - pos[b][0]), abs(pos[a][1] - pos[b][1]))) == [1, 2]] for a in pos}
assert adj[5] == [] and all(5 not in v for v in adj.values())
print('с клетки → на какие клетки')
for a in pos:
    if a != 5: print(a, '→', *adj[a])
ways = [p for p in permutations([1, 2, 3, 4, 6, 7, 8, 9]) if all(y in adj[x] for x, y in zip(p, p[1:]))]
one = [p for p in ways if p[0] < p[-1]]
assert len(ways) == 2 * len(one)
circle = [1, 6, 7, 2, 9, 4, 3, 8]
E = {frozenset(e) for e in zip(circle, circle[1:] + circle[:1])}
assert E == {frozenset((a, b)) for a in adj for b in adj[a]}          # схема ходов — ровно этот круг
skipped = [E - {frozenset(e) for e in zip(p, p[1:])} for p in one]
assert all(len(s) == 1 for s in skipped) and len({next(iter(s)) for s in skipped}) == len(E)
print('порядков', len(ways), '; N(обходов) =', len(one), '; N(отрезков круга, которые можно пропустить) =', len(E))
assert len(one) == len(E) == 8
for p, s in zip(one, skipped): print(*p, sep=', ', end=''); print('  пропущен отрезок', sorted(*s))
