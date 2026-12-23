"""Глава 4: дорожки из 3 и 4 плиток с общей плиткой x, числа 1, 2, 3, 4, 6, 8 по одному разу, произведения дорожек равны."""
from itertools import permutations, combinations
from math import prod
from collections import Counter

NUM = (1, 2, 3, 4, 6, 8)
every = list(permutations(NUM))                       # x, l, r, t, m, b
ok = [s for s in every if s[0] * s[1] * s[2] == s[0] * s[3] * s[4] * s[5]]
worlds = Counter(tuple(sorted(s[1:3])) for s in ok)
print('всего расстановок', len(every), 'ответ', len(ok), 'миры', dict(worlds))
assert len(every) == 720 and len(ok) == 48
assert worlds == {(2, 6): 12, (3, 4): 12, (3, 8): 12, (4, 6): 12}
WORLDS = {(2, 6): ((1, 3, 4), 8), (3, 4): ((1, 2, 6), 8), (3, 8): ((1, 4, 6), 2), (4, 6): ((1, 3, 8), 2)}
for w, (triple, x) in WORLDS.items():
    W = [s for s in ok if tuple(sorted(s[1:3])) == w]
    assert {tuple(sorted(s[3:])) for s in W} == {triple} and {s[0] for s in W} == {x}
    rows = Counter(s[1] for s in W)
    assert rows == {w[0]: 6, w[1]: 6}
    print('мир', w, 'тройка', triple, 'x', x, 'строк по l', dict(rows))

# таблица пар: произведение и тройки из других чисел
T, P3 = {}, {}
for p in combinations(NUM, 2):
    rest = [n for n in NUM if n not in p]
    P3[p] = sorted(prod(t) for t in combinations(rest, 3))
    T[p] = [t for t in combinations(rest, 3) if prod(t) == prod(p)]
    print(p, prod(p), T[p] or 'нет', 'произведения троек', P3[p])
assert len(T) == 15 and {p: t for p, t in T.items() if t} == {w: [t] for w, (t, _) in WORLDS.items()}

# причины отказа
least = lambda no: min(prod(t) for t in combinations([n for n in NUM if n not in no], 3))
assert least({1}) == 24 and least({2}) == 12
assert [prod((1, n)) for n in NUM[1:]] == [2, 3, 4, 6, 8] and (prod((2, 3)), prod((2, 4))) == (6, 8)
assert P3[2, 8] == [12, 18, 24, 72] and P3[4, 8] == [6, 12, 18, 36] and max(P3[6, 8]) == 24
assert all(n % 3 for n in NUM if n not in (3, 6))

# ловушки
no_order = len({(s[0], frozenset(s[1:3]), frozenset(s[3:])) for s in ok})
print('ловушки: без порядков', no_order, '· только пара {2, 6}', worlds[2, 6])
assert (no_order, worlds[2, 6]) == (4, 12)
