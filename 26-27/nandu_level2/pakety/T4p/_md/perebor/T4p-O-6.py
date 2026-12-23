"""T4p-O-6: трибуна, в ряду 1 два места, в каждом следующем на два больше; где место 500."""
seat, r, length, where, last = 0, 0, 0, {}, {}
while seat < 1000:
    r, length = r + 1, length + 2
    for j in range(1, length + 1):
        seat += 1
        where[seat] = (r, j)
    last[r] = seat

assert [(sum(q == n for q, _ in where.values()), last[n]) for n in range(1, 6)] == [(2, 2), (4, 6), (6, 12), (8, 20), (10, 30)]
assert [2 + 4, 6 + 6, 12 + 8, 20 + 10] == [last[n] for n in range(2, 6)]
for n in last:                                # первая формула: номер последнего места ряда
    assert last[n] == sum(2 * i for i in range(1, n + 1))
row = min(n for n in last if last[n] >= 500)
assert where[500] == (row, 500 - last[row - 1])
print('OK, ответ: ряд', row, '· место в ряду', where[500][1], '· последние места рядов', last[row - 1], last[row])
