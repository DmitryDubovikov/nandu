# R2: белка: сначала 5, круг +9, −4, +2; сколько после дня 38.
t = [5]
for d in range(1, 101): t.append(t[-1] + (9, -4, 2)[(d - 1) % 3]); assert t[-1] >= 0
assert t[:7] == [5, 14, 10, 12, 21, 17, 19]
assert all(t[i + 3] == t[i] + 7 for i in range(98))
assert not any(all(t[i + k] - t[i] == t[k] - t[0] for i in range(98)) for k in (1, 2))
assert divmod(38, 3) == (12, 2) and t[36] == 89 and t[37] == 98 and t[38] == 94
print('ok: R2 после дня 38 орехов', t[38], 'ловушка «забыть остаток»', 5 + 7 * (38 // 3))
