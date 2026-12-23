"""T4-O-7, качели на площадке: полный перебор всех 6! рассадок прямо по условию."""
from itertools import permutations, combinations
from collections import Counter
NUM = (3, 5, 6, 8, 9, 11)
# p = (левая: лев., прав.; средняя: лев., прав.; правая: лев., прав.)
allp = list(permutations(NUM))
good = [p for p in allp if p[0] + p[1] == p[4] + p[5]]
assert len(allp) == 720 and good == sorted(good)
# список: первые пять годных рассадок по порядку
assert good[:5] == [(3, 8, 9, 11, 5, 6), (3, 8, 9, 11, 6, 5), (3, 8, 11, 9, 5, 6), (3, 8, 11, 9, 6, 5),
                    (3, 11, 5, 9, 6, 8)]
# рядом с 3 не годятся 5 и 6: суммы 8 и 9 даёт только одна пара
pairs = Counter(sum(q) for q in combinations(NUM, 2))
assert pairs[3 + 5] == pairs[3 + 6] == 1
# обмен на любой качели сохраняет верность
G = set(good)
for a, b, m, n, r, s in good:
    assert {(b, a, m, n, r, s), (a, b, n, m, r, s), (a, b, m, n, s, r)} <= G
# первая формула
sets = Counter(tuple(tuple(sorted(p[i:i + 2])) for i in (0, 2, 4)) for p in good)
assert set(sets.values()) == {2 * 2 * 2}
assert len(sets) == 10 and len(good) == len(sets) * 2 * 2 * 2 == 80
print('рассадок:', len(allp), '| ответ:', len(good), '| наборов пар по качелям:', len(sets))
for s in sorted(sets, key=lambda s: (sum(s[0]), s)):
    print('  сумма', sum(s[0]), 'левая', s[0], 'средняя', s[1], 'правая', s[2], '| порядков', sets[s])
