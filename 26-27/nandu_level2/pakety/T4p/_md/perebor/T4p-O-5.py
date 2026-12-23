"""T4p-O-5: удары робота-барабанщика; в тактах 1–5 по 3, 1, 4, 2, 2, дальше так же; всего 152 такта."""
FIRST, T = [3, 1, 4, 2, 2], 152
row = list(FIRST)
while len(row) < T:
    row.append(row[-5])                       # такт как такт на 5 раньше
total = 0
for h in row:                                 # считаем удары такт за тактом
    total += h

assert row[:10] == [3, 1, 4, 2, 2, 3, 1, 4, 2, 2]                       # таблица
assert min(p for p in range(1, 20) if all(row[i] == row[i + p] for i in range(T - p))) == 5
full, rest = divmod(T, 5)
assert rest > 0 and row[full * 5:] == FIRST[:rest]
assert total == (3 + 1 + 4 + 2 + 2) * full + sum(row[full * 5:])        # первая формула
print('OK, ответ:', total, 'ударов · полных периодов', full, '· тактов в неполном', rest)
