# T3-O-4: гуппи и меченосцы в аквариуме.
# Каждого вида не меньше 3, гуппи хотя бы вдвое больше меченосцев, всего не больше 36.
# Перебор «в лоб»: все пары (меченосцев, гуппи) от 0 до 36, отбор по условиям.

pairs = [(m, g) for m in range(0, 37) for g in range(0, 37)
         if m >= 3 and g >= 3 and g >= 2 * m and g + m <= 36]
print('ответ N =', len(pairs))
assert len(pairs) == 145

# Таблица «Выпиши по порядку»: меченосцев 3, 4, 5, 6
table = {3: (6, 33, 28), 4: (8, 32, 25), 5: (10, 31, 22), 6: (12, 30, 19)}
for m, (lo, hi, cnt) in table.items():
    gs = sorted(g for (mm, g) in pairs if mm == m)
    print(m, 'гуппи от', gs[0], 'до', gs[-1], 'всего', len(gs))
    assert (gs[0], gs[-1], len(gs)) == (lo, hi, cnt)
    assert gs == list(range(lo, hi + 1))

# Последний непустой мир — 12 меченосцев (гуппи 24), мир 13 пуст (26 > 23)
worlds = {m: len([1 for (mm, g) in pairs if mm == m]) for m in range(0, 37)}
assert worlds[12] == 1 and worlds[13] == 0 and all(worlds[m] == 0 for m in range(13, 37))
assert all(worlds[m] == 0 for m in range(0, 3))
print('миры 3..12:', [worlds[m] for m in range(3, 13)])
assert [worlds[m] for m in range(3, 13)] == list(range(28, 0, -3))

# Первая формула: N = N(меченосцев 3) + … + N(меченосцев 12)
assert sum(worlds[m] for m in range(3, 13)) == len(pairs)
print('OK')
