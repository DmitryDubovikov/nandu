# E06: музей, восемь залов, одиннадцать дверей; обход через каждый зал ровно один раз (все 8! порядков).
from itertools import permutations
E = [(1, 2), (2, 3), (2, 6), (3, 4), (3, 5), (4, 5), (4, 6), (5, 7), (5, 8), (6, 7), (6, 8)]
A = {n: sorted([v if u == n else u for u, v in E if n in (u, v)]) for n in range(1, 9)}
for n in A:
    print('зал', n, '| двери в', A[n], '|', len(A[n]))
ALL = list(permutations(range(1, 9)))
W = [p for p in ALL if all(b in A[a] for a, b in zip(p, p[1:]))]
assert all((p[0] == 1) != (p[-1] == 1) for p in W)              # зал 1 всегда ровно на одном конце
U = sorted(p for p in W if p[0] == 1)
print('порядков', len(ALL), '| маршрутов', len(W), '| ОТВЕТ обходов', len(U), U)
TEXT = [(1, 2, 3, 4, 5, 7, 6, 8), (1, 2, 3, 4, 5, 8, 6, 7), (1, 2, 3, 4, 6, 7, 5, 8), (1, 2, 3, 4, 6, 8, 5, 7)]
assert U == TEXT and len(W) == 2 * len(U)
for e, m in ((7, 8), (8, 7)):
    w = [p for p in U if p[-1] == e]
    print(f'N(на концах 1 и {e}) =', len(w), w)
    assert w == [(1, 2, 3, 4, 5, m, 6, e), (1, 2, 3, 4, 6, m, 5, e)]
assert sum(p[-1] in (7, 8) for p in U) == len(U)


def leaves(path):                                               # от зала с ветвлением: полные обходы и тупики
    nxt = [n for n in A[path[-1]] if n not in path]
    return [path] if not nxt else [q for n in nxt for q in leaves(path + (n,))]


L = leaves((1,)); D = [p for p in L if len(p) < 8]
print('от зала 1 с ветвлением: путей', len(L), '| полных', len(L) - len(D), '| тупиков', len(D))
for p in D:
    print('  тупик', p, 'не пройдены', sorted(set(A) - set(p)))
assert (1, 2, 3, 5, 7, 6, 8) in D
print('дальше из 2 (после 1):', [n for n in A[2] if n != 1], '| из 3 и 6 (после 1, 2):',
      [n for n in A[3] if n != 2], [n for n in A[6] if n != 2])
print('ловушка «с обоих концов»:', len(W), '| 8, 6, 7, 5, 4, 3, 2, 1 — обход:', (8, 6, 7, 5, 4, 3, 2, 1) in W)
print('ловушка «начать с зала 4»:', sum(p[0] == 4 for p in W), '| 4, 3, 5, 7, 6, 2, 1 — тупик:',
      (4, 3, 5, 7, 6, 2, 1) in leaves((4,)))
print('ловушка «7 и 8 между 5 и 6» (оба не на концах):', sum(not {7, 8} & {p[0], p[-1]} for p in W))
