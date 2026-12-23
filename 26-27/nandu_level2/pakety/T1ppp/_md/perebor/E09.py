"""Глава 9 учебника Т1‴: 77 мест в зале — ряды по 8 и по 12 кресел, диваны на 3 места.

8 · N8 + 12 · N12 + 3 · N3 = 77; N8 >= 1, N12 >= 1, 1 <= N3 <= 8.
python3 26-27/nandu_level2/pakety/T1ppp/_md/perebor/E09.py
"""
T = 77
R = range(0, T + 1)                       # заведомо шире: 77 рядов или диванов — это уже больше 77 мест
ALL = [(p, q, x) for x in R for q in R for p in R if 8 * p + 12 * q + 3 * x == T]


def ok(p, q, x):
    return p >= 1 and q >= 1 and 1 <= x <= 8


res = [s for s in ALL if ok(*s)]
print('все возможности (N8, N12, N3):', res)
OTVET = [(7, 1, 3), (4, 3, 3), (1, 5, 3), (4, 2, 7), (1, 4, 7)]
assert sorted(res) == sorted(OTVET) and len(set(OTVET)) == 5

# рамка: сумма с остатком и таблица N3 | 3 · N3 | деление на 4 | остаток
assert T == 4 * 19 + 1
TAB = [(1, 3, 0, 3), (2, 6, 1, 2), (3, 9, 2, 1), (4, 12, 3, 0),
       (5, 15, 3, 3), (6, 18, 4, 2), (7, 21, 5, 1), (8, 24, 6, 0)]
assert [r[0] for r in TAB] == list(range(1, 9))
for x, m, ch, ost in TAB:
    assert 3 * x == m == 4 * ch + ost and 0 <= ost < 4
assert [r[0] for r in TAB if r[3] == 1] == [3, 7] == sorted({s[2] for s in res})

# миры: N12 | 2 · N8 | N8 (None — нечётное, не подходит)
MIRY = {3: (68, 17, 5, [(1, 14, 7), (2, 11, None), (3, 8, 4), (4, 5, None), (5, 2, 1)]),
        7: (56, 14, 4, [(1, 11, None), (2, 8, 4), (3, 5, None), (4, 2, 1)])}
for x, (mest, k, gr, rows) in MIRY.items():
    assert T - 3 * x == mest == 4 * k
    assert 3 * gr <= k - 2 < 3 * (gr + 1)
    assert [r[0] for r in rows] == list(range(1, gr + 1))
    for q, d, p in rows:
        assert k - 3 * q == d
        assert (p is None and d % 2 == 1) or 2 * p == d
    assert sorted((p, q, x) for q, d, p in rows if p) == sorted(s for s in res if s[2] == x)

# ловушки
assert [x for x in range(1, 9) if x % 4 == 1] == [1, 5]
assert (T - 3 * 1, T - 3 * 5) == (74, 62) and 74 % 4 and 62 % 4
assert [s for s in ALL if 1 <= s[2] <= 8 and s not in res] == [(7, 0, 7)]

# сколько пар (N8, N12) пришлось бы проверять без приёма
print('пар (N8, N12) без приёма:', sum(1 for p in range(1, 10) for q in range(1, 7) if 8 * p + 12 * q + 3 <= T))
print('всё сошлось')
