# T6-O-6: пещера, семь гротов и девять ходов. Полный перебор 7! порядков.
from itertools import permutations
E = ['12', '23', '24', '35', '45', '36', '56', '47', '57']
adj = {n: sorted(e.replace(n, '') for e in E if n in e) for n in '1234567'}
print('грот | ходы в гроты | сколько')
for n in adj: print(n, '|', *adj[n], '|', len(adj[n]))
ways = [p for p in permutations('1234567') if all(y in adj[x] for x, y in zip(p, p[1:]))]
one = [p for p in ways if p[0] < p[-1]]
assert len(ways) == 2 * len(one)
assert {''.join(p) for p in one} == {'1236547', '1236574', '1247536', '1247563'}
assert all(p[0] == '1' for p in one)                                   # грот 1 всегда на конце
for g, pair in (('6', '35'), ('7', '45')):                             # на конце или между своими двумя
    assert all(p[-1] == g or {p[p.index(g) - 1], p[p.index(g) + 1]} == set(pair) for p in one)
W = {'на концах 1 и 6': [p for p in one if {p[0], p[-1]} == {'1', '6'}],
     'на концах 1 и 7': [p for p in one if {p[0], p[-1]} == {'1', '7'}],
     '6 и 7 не на концах': [p for p in one if not {p[0], p[-1]} & {'6', '7'}]}
for k, v in W.items(): print(f'N({k}) = {len(v)}:', '; '.join(', '.join(p) for p in v))
assert sum(map(len, W.values())) == len(one) == 4
print('порядков', len(ways), '; N(обходов) =', len(one))
