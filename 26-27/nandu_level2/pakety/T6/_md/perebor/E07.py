"""Глава 7: семь островов, восемь мостов (два ромба с общим островом 4). Все 7! порядков."""
from itertools import permutations
E = {frozenset(map(int, e)) for e in ('12', '13', '24', '34', '45', '46', '57', '67')}
adj = lambda v: sorted(w for w in range(1, 8) if frozenset((v, w)) in E)
print('мосты с островов:', {v: adj(v) for v in range(1, 8)})
ok = lambda p: all(frozenset(q) in E for q in zip(p, p[1:]))
A = [p for p in permutations(range(1, 8)) if ok(p)]
W = [p for p in A if p[0] in (2, 3)]
assert all({p[0], p[-1]} & {2, 3} and {p[0], p[-1]} & {5, 6} for p in A)      # концы: 2 или 3 и 5 или 6
assert {frozenset((p, p[::-1])) for p in A} == {frozenset((p, p[::-1])) for p in W}
print('порядков в обе стороны:', len(A), '| обходов:', len(W))
M2, M3 = [p for p in W if p[0] == 2], [p for p in W if p[0] == 3]
print('N(2 на конце) =', len(M2), M2); print('N(3 на конце) =', len(M3), M3)
sw = lambda p: tuple({2: 3, 3: 2}.get(x, x) for x in p)
print('обмен 2 и 3 переводит мир в мир:', [sw(p) for p in M2] == M3 and [sw(p) for p in M3] == M2,
      '| всё множество в себя:', {sw(p) for p in A} == set(A))
assert all(p[:4] == (2, 1, 3, 4) for p in M2)
TEXT = [(2, 1, 3, 4, 5, 7, 6), (2, 1, 3, 4, 6, 7, 5), (3, 1, 2, 4, 5, 7, 6), (3, 1, 2, 4, 6, 7, 5)]
print('список в тексте совпадает:', TEXT == W)
print('ловушки: только 2 на конце', len(M2), '| обе стороны', len(A), '| начало с острова 4:', sum(p[0] == 4 for p in A))
