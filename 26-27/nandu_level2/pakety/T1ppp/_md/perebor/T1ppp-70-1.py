"""T1ppp-70-1 — шахматный турнир: полный перебор по условию, сверка с текстом задачи."""
import os
import re
import sys

PARTIY, OCHKOV = 35, 75


def perebor(hotya_by=1, kratno=4, filtr=lambda n4, n7: n7 <= n4):
    """Все (N1, N2, N4, N7) от 0 до 35 без ограничений из решения."""
    r = range(PARTIY + 1)
    return {(a, b, d, f) for a in r for b in r for d in r for f in r
            if a + b + d + f == PARTIY and a + 2 * b + 4 * d + 7 * f == OCHKOV
            and min(a, b, d, f) >= hotya_by and b % kratno == 0 and filtr(d, f)}


OTVET = [(20, 4, 10, 1), (21, 4, 8, 2), (22, 4, 6, 3), (23, 4, 4, 4),
         (12, 16, 6, 1), (13, 16, 4, 2), (4, 28, 2, 1)]

vse = perebor()
for v in sorted(vse, key=lambda t: (t[1], t[3])):
    print(v)
assert vse == set(OTVET) and len(OTVET) == 7

# значения N2: граница 31, кратные 4, остаток 1 при делении на 3
assert 40 - 3 - 6 == 31
kratnye = [n for n in range(4, 32) if n % 4 == 0]
assert kratnye == [4, 8, 12, 16, 20, 24, 28]
assert [n % 3 for n in kratnye] == [1, 2, 0, 1, 2, 0, 1]
assert [n for n in kratnye if n % 3 == 40 % 3] == [4, 16, 28]

# таблицы миров: (N7, N4, годится?, N1)
MIRY = {4: (12, 31, [(1, 10, 1, 20), (2, 8, 1, 21), (3, 6, 1, 22), (4, 4, 1, 23), (5, 2, 0, None)]),
        16: (8, 19, [(1, 6, 1, 12), (2, 4, 1, 13), (3, 2, 0, None)]),
        28: (4, 7, [(1, 2, 1, 4)])}
for n2, (m, ost, stroki) in MIRY.items():
    assert (40 - n2) == 3 * m and 35 - n2 == ost
    assert [s[0] for s in stroki] == [f for f in range(1, 40) if m - 2 * f >= 1]
    for n7, n4, da, n1 in stroki:
        assert n4 == m - 2 * n7 and (n7 <= n4) == bool(da)
        if da:
            assert n1 == ost - n4 - n7 and (n1, n2, n4, n7) in vse

# ловушки
strogo = perebor(filtr=lambda n4, n7: n7 < n4)
assert vse - strogo == {(23, 4, 4, 4)} and len(strogo) == 6
nol = perebor(hotya_by=0)
assert nol - vse == {(19, 4, 12, 0), (11, 16, 8, 0), (3, 28, 4, 0)}
bez = perebor(filtr=lambda n4, n7: True)
assert bez - vse == {(24, 4, 2, 5), (14, 16, 2, 3)}

# таблица ответа в тексте (путь к файлу задачи — аргументом)
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    tekst = open(sys.argv[1], encoding="utf-8").read()
    st = re.findall(r"^\| \d \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \+ (\d+) \+ (\d+) \+ (\d+) = 75 \|$", tekst, re.M)
    st = [tuple(map(int, s)) for s in st]
    assert [s[:4] for s in st] == OTVET
    assert all(s[4:] == (s[0], 2 * s[1], 4 * s[2], 7 * s[3]) and sum(s[4:]) == 75 for s in st)
    print("таблица ответа в тексте сверена")
print("OK: возможностей", len(vse))
