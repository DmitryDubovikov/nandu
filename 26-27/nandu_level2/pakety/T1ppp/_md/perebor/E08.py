"""Глава 8 учебника Т1‴: 74 туриста в лодках на 2, 8 и 10 мест, все места заняты.

2 · N2 + 8 · N8 + 10 · N10 = 74; N2 >= 1 кратно 3, N8 >= 1 чётное, N10 >= 1.
python3 26-27/nandu_level2/pakety/T1ppp/_md/perebor/E08.py
"""
T = 74
R = range(0, T + 1)                       # заведомо шире: лодок не больше, чем туристов
ALL = [(p, q, r) for p in R for q in R if 2 * p + 8 * q <= T
       for r in R if 2 * p + 8 * q + 10 * r == T]
POL = [s for s in ALL if min(s) >= 1]     # каждого вида хотя бы одна

res = [s for s in POL if s[0] % 3 == 0 and s[1] % 2 == 0]
print('все возможности (N2, N8, N10):', res)
OTVET = [(24, 2, 1), (9, 2, 4), (6, 4, 3), (3, 6, 2)]
assert sorted(res) == sorted(OTVET) and len(set(OTVET)) == 4
assert all(p + 4 * q + 5 * r == 37 for p, q, r in ALL)

# границы: остальные неизвестные наименьшие (3, 2, 1)
assert 37 - 4 * 2 - 5 * 1 == 24
assert 37 - 3 - 5 * 1 == 29 and 29 // 4 == 7
assert 37 - 3 - 4 * 2 == 26 and 26 // 5 == 5
assert all(p <= 24 and q <= 7 and r <= 5 for p, q, r in res)

# таблица рамки: значения и сколько их
Z2 = [v for v in range(1, 25) if v % 3 == 0]
Z8 = [v for v in range(1, 8) if v % 2 == 0]
Z10 = list(range(1, 6))
assert Z2 == [3, 6, 9, 12, 15, 18, 21, 24] and Z8 == [2, 4, 6] and Z10 == [1, 2, 3, 4, 5]
assert (len(Z2), len(Z8), len(Z10)) == (8, 3, 5)

# миры: N8 -> (число в уравнении, граница N10, строки N10 | N2 | кратно 3?)
MIRY = {2: (29, 5, [(1, 24, 1), (2, 19, 0), (3, 14, 0), (4, 9, 1), (5, 4, 0)]),
        4: (21, 3, [(1, 16, 0), (2, 11, 0), (3, 6, 1)]),
        6: (13, 2, [(1, 8, 0), (2, 3, 1)])}
for q, (k, gr, rows) in MIRY.items():
    assert 37 - 4 * q == k and (k - 3) // 5 == gr
    assert [r[0] for r in rows] == list(range(1, gr + 1))
    for r, p, da in rows:
        assert p == k - 5 * r and (p % 3 == 0) == bool(da)
    assert sorted((p, q, r) for r, p, da in rows if da) == sorted(s for s in res if s[1] == q)

# сумма мест в таблице ответа
for (p, q, r), m in zip(OTVET, [(48, 16, 10), (18, 16, 40), (12, 32, 30), (6, 48, 20)]):
    assert (2 * p, 8 * q, 10 * r) == m and sum(m) == T

# ловушки
bez_chet = [s for s in POL if s[0] % 3 == 0]
print('без «чётное»:', len(bez_chet), bez_chet)
nuli = [s for s in ALL if s[0] % 3 == 0 and s[1] % 2 == 0]
print('с нулями:', len(nuli), [s for s in nuli if s not in res])
bez3 = [s for s in POL if s[1] % 2 == 0]
print('без «кратно 3»:', len(bez3), bez3)
assert len(bez_chet) == 8 and (12, 5, 1) in bez_chet
assert len(nuli) == 8 and (0, 8, 1) in nuli and (12, 0, 5) in nuli
print('всё сошлось')
