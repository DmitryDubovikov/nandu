"""Глава 5: лоток 2 × 3, гирьки 3, 4, 6, 9, 12, 15 по одной; t1 · b1 = 36; b2 > b1."""
from itertools import permutations
from collections import Counter

W = (3, 4, 6, 9, 12, 15)
every = list(permutations(W))                                    # t1, t2, t3, b1, b2, b3
ok = [s for s in every if s[0] * s[3] == 36 and s[4] > s[3]]
worlds = Counter((s[0], s[3]) for s in ok)
print('всего расстановок', len(every), '· ответ', len(ok), '· миры', dict(sorted(worlds.items())))
assert len(every) == 720 and len(ok) == 60
assert worlds == {(3, 12): 6, (4, 9): 12, (9, 4): 18, (12, 3): 24}

# таблица пар
rows = {t: ('да' if 36 % t == 0 and 36 // t in W and 36 // t != t else 'нет') for t in W}
print('таблица t1:', rows)
assert [t for t in W if rows[t] == 'да'] == [3, 4, 9, 12] and 36 // 6 == 6 and 36 % 15

# таблицы миров: b2 → число строк
want = {(3, 12): {4: 0, 6: 0, 9: 0, 15: 6}, (4, 9): {3: 0, 6: 0, 12: 6, 15: 6},
        (9, 4): {3: 0, 6: 6, 12: 6, 15: 6}, (12, 3): {4: 6, 6: 6, 9: 6, 15: 6}}
for w, tab in want.items():
    got = Counter(s[4] for s in ok if (s[0], s[3]) == w)
    assert {b: got[b] for b in W if b not in w} == tab
    print('мир', w, tab)
assert sorted((s[1], s[2], s[5]) for s in ok if (s[0], s[3], s[4]) == (3, 12, 15)) == [
    (4, 6, 9), (4, 9, 6), (6, 4, 9), (6, 9, 4), (9, 4, 6), (9, 6, 4)]

# ловушки
half = worlds[3, 12] + worlds[4, 9]
same = 4 * worlds[3, 12]
free = sum(s[0] * s[3] == 36 for s in every)
print('ловушки: без переставленных пар', half, '· все миры как первый', same, '· без условия на b2', free)
assert (half, same, free) == (18, 24, 96)
