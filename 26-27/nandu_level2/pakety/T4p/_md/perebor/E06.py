"""Глава 6: аппарат печатает 1, 2, 2, 3, 3, 3, … (число m — m раз), остановлен на 200 числах.
Лента строится целиком по одному числу, без формулы суммы; ответы и все строки списков сверяются с лентой."""
STOP, ASK, NUM = 200, 150, 12


def lenta(stop):
    tape, m, left = [], 1, 1
    while len(tape) < stop:
        tape.append(m)
        left -= 1
        if left == 0:
            m += 1
            left = m
    return tape


tape = lenta(STOP)
last = lambda t, m: max(i for i, v in enumerate(t, 1) if v == m)
assert len(tape) == 200 and tape[:15] == [1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 5]

# ответы
assert tape[ASK - 1] == 17
assert last(tape, NUM) == 78
assert tape[-1] == 20 and tape.count(20) == 10
assert [i for i, v in enumerate(tape, 1) if v == 20] == list(range(191, 201))

# списки: номера последних мест кусков 1–20 (кусок 20 — на ленте, которую не остановили)
full = lenta(210)
ends = [last(full, m) for m in range(1, 21)]
assert ends == [1, 3, 6, 10, 15, 21, 28, 36, 45, 55, 66, 78, 91, 105, 120, 136, 153, 171, 190, 210]
assert all(full.count(m) == m for m in range(1, 21))
assert all(b == a + m for m, a, b in zip(range(2, 21), ends, ends[1:]))
assert 1 + 2 + 3 + 4 + 5 == ends[4]
assert [i for i, v in enumerate(tape, 1) if v == 4] == [7, 8, 9, 10]

# первый кусок, у которого номер последнего места не меньше спрошенного
first = lambda p: next(m for m, e in enumerate(ends, 1) if e >= p)
assert all(tape[p - 1] == first(p) for p in range(1, 201))
assert (first(150), first(200), 200 - ends[18]) == (17, 20, 10)

# ловушки
assert max(m for m, e in enumerate(ends, 1) if e < 150) == 16 and last(tape, 16) == 136
assert sum(range(1, 12)) == 66 and tape[65] == 11 and last(tape, 11) == 66
assert 190 + 20 == 210
print('OK', tape[ASK - 1], last(tape, NUM), tape[-1], tape.count(20))
