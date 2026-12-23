"""T4p-70-1: таблица стеллажа строится целиком, число за числом, без периода и формул решения."""
T, num, x = {}, 0, 0                      # T[строка, столбец] = число
while x < 800:
    x += 1
    h = (4, 3, 2)[(x - 1) % 3]            # сколько чисел в столбце, они занимают верхние строки
    for r in (range(1, h + 1) if x % 2 else range(h, 0, -1)):
        num += 1
        T[r, x] = num
where = {v: p for p, v in T.items()}
col = lambda x: [T[r, x] for r in range(1, 5) if (r, x) in T]      # сверху вниз
# ответы
assert col(52) == [157, 156, 155, 154]
assert where[700] == (3, 233)
assert where[2034] == (1, 678)
# рисунок и таблица признаков
assert max(col(8)) == 25 and sorted(sum((col(x) for x in range(1, 7)), [])) == list(range(1, 19))
table = [(1, 4), (0, 3), (1, 2), (0, 4), (1, 3), (0, 2), (1, 4), (0, 3)]      # 1 — сверху вниз
assert [(int(col(x) == sorted(col(x))), len(col(x))) for x in range(1, 9)] == table
# таблица роста
assert [[T.get((r, x)) for x in (1, 7, 2, 8)] for r in range(1, 5)] == \
    [[1, 19, 7, 25], [2, 20, 6, 24], [3, 21, 5, 23], [4, 22, None, None]]
# (*) на всей таблице; меньшие периоды 1–5 не годятся
same = lambda p: all(((r, x) in T) == ((r, x + p) in T) for r in range(1, 5) for x in range(1, 801 - p)) and \
    len({T[r, x + p] - T[r, x] for r, x in T if (r, x + p) in T}) == 1
assert [p for p in range(1, 13) if same(p)] == [6, 12]
assert all(T[r, x + 6] == T[r, x] + 18 for r, x in T if x <= 794)
# деления и опорные места
assert divmod(52, 6) == (8, 4) and col(4) == [13, 12, 11, 10] and [v + 144 for v in col(4)] == col(52)
assert divmod(700, 18) == (38, 16) and where[16] == (3, 5) and 5 + 38 * 6 == 233
assert divmod(2034, 18) == (113, 0) and where[18] == (1, 6) and 6 + 112 * 6 == 678 and 18 + 112 * 18 == 2034


# ложный период p с ростом g: ответы на все три вопроса должны отличаться от верных
def lozh(p, g):
    n, x0 = divmod(52 - 1, p)
    res = [[v + n * g for v in col(x0 + 1)]]
    for N in (700, 2034):
        n, v = divmod(N - 1, g)
        r, x1 = where[v + 1]
        res.append((r, x1 + n * p))
    return res


assert lozh(6, 18) == [col(52), where[700], where[2034]]
for p, g in ((2, 7), (3, 9), (6, 24)):
    w = lozh(p, g)
    print('ложный период', p, 'рост', g, w)
    assert w[0] != col(52) and w[1] != where[700] and w[2] != where[2034]
# ловушки
assert divmod(700, 9) == (77, 7) and where[7][0] == 1
assert divmod(700, 24) == (29, 4) and where[4] == (4, 1) and 1 + 29 * 6 == 175
assert 6 + 113 * 6 == 684
print('OK')
