"""Глава 0, пример 4 «Карточки»: ряд строится только из «три подряд дают 12»; сверка равенств, ряда и ответов."""
good = []
for v3 in range(-200, 201):                # карточка 3 перебрана, остальные вынуждены суммой 12
    v = [5, 3, v3]
    while len(v) < 50:
        v.append(12 - v[-1] - v[-2])
    if all(sum(v[i:i + 3]) == 12 for i in range(48)):
        good.append(v)
assert len(good) == 1
v = good[0]
assert v[2] == 4 and v[:6] == [5, 3, 4, 5, 3, 4]
assert v[3] == v[0] and v[4] == v[1] and v[5] == v[2]
assert divmod(50, 3) == (16, 2) and v[49] == v[1] == 3 and v[48:] == [5, 3]
assert sum(v) == 12 * 16 + 5 + 3 == 200
print('R4 OK')
