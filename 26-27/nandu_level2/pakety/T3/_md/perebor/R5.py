# R5: Лёва, Миша, Нина, Оля в ряд, Л и М рядом: 12, группы по местам близнецов 4,4,4 (строки по алфавиту).
from itertools import permutations
w = sorted(''.join(p) for p in permutations('ЛМНО') if abs(p.index('Л') - p.index('М')) == 1)
g = {}
for r in w:
    i = min(r.index('Л'), r.index('М')) + 1
    g.setdefault((i, i + 1), []).append(r)
tab = {(1, 2): ['ЛМНО', 'ЛМОН', 'МЛНО', 'МЛОН'],
       (2, 3): ['НЛМО', 'НМЛО', 'ОЛМН', 'ОМЛН'],
       (3, 4): ['НОЛМ', 'НОМЛ', 'ОНЛМ', 'ОНМЛ']}
assert g == tab, g
assert [len(v) for v in tab.values()] == [4, 4, 4]
print("N =", len(w)); assert len(w) == 12
