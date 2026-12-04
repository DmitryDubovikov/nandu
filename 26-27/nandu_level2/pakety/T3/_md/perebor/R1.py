# R1: награды четырём финалистам. а) кубок и медаль (разные): 12, группы 3,3,3,3; б) две одинаковые грамоты: 6, группы 3,2,1.
from itertools import product
F = [1, 2, 3, 4]
a = [(x, y) for x, y in product(F, F) if x != y]                       # (у кого кубок, у кого медаль)
b = {frozenset((x, y)) for x, y in product(F, F) if x != y}             # грамоты одинаковые: только пара финалистов
ta = {1: [2, 3, 4], 2: [1, 3, 4], 3: [1, 2, 4], 4: [1, 2, 3]}
tb = {1: [2, 3, 4], 2: [3, 4], 3: [4]}
assert {k: sorted(y for x, y in a if x == k) for k in F} == ta
gb = {}
for s in b: gb.setdefault(min(s), []).append(max(s))
assert {k: sorted(v) for k, v in gb.items()} == tb
assert [len(ta[k]) for k in F] == [3, 3, 3, 3] and [len(tb[k]) for k in (1, 2, 3)] == [3, 2, 1]
print("а)", len(a), "б)", len(b)); assert (len(a), len(b)) == (12, 6)
