"""Глава 5 учебника Т1‴: номер ABC = 16 · (A + B + C). Полный перебор и сверка с текстом решения."""
from itertools import product

D = range(10)
OTVET = [144, 192, 288]

# все числа от 0 до 9999, а не только трёхзначные: сумма цифр берётся из записи числа
vse = [n for n in range(10000) if n == 16 * sum(map(int, str(n)))]
resh = [n for n in vse if 100 <= n <= 999]
print("номера:", resh, "без условия «трёхзначный»:", vse)
assert resh == OTVET and vse == [0] + OTVET

# ходы над уравнением и (*) — на всех тройках цифр
for a, b, c in product(D, repeat=3):
    n = int(f"{a}{b}{c}")
    assert n == 100 * a + 10 * b + c
    assert n - 16 * (a + b + c) == 84 * a - 6 * b - 15 * c == 3 * (28 * a - 2 * b - 5 * c)

# граница A: 28 · A ≤ 63
assert max(2 * b + 5 * c for b, c in product(D, repeat=2)) == 63
assert [28 * a for a in (1, 2, 3)] == [28, 56, 84]
assert [a for a in range(1, 10) if 28 * a <= 63] == [1, 2]

# таблицы миров: A -> (значения C, строка 2 · B, строка B)
N = None
TABL = {
    1: (range(0, 6), [28, 23, 18, 13, 8, 3], [14, N, 9, N, 4, N]),
    2: (range(0, 10), [56, 51, 46, 41, 36, 31, 26, 21, 16, 11], [28, N, 23, N, 18, N, 13, N, 8, N]),
}
assert [c for c in D if 28 - 5 * c >= 0] == list(range(0, 6))
stroki = []
for a, (cc, dva_b, stroka_b) in TABL.items():
    assert dva_b == [28 * a - 5 * c for c in cc]
    assert stroka_b == [x // 2 if x % 2 == 0 else N for x in dva_b]
    stroki += [(a, b, c) for c, b in zip(cc, stroka_b) if b is not N]
    mir = [100 * a + 10 * b + c for c, b in zip(cc, stroka_b) if b is not N and b <= 9]
    assert sorted(mir) == [n for n in OTVET if n // 100 == a]

# таблица ответа
for n, s in ((144, 9), (192, 12), (288, 18)):
    assert sum(map(int, str(n))) == s and 16 * s == n

# ловушки
assert [n for n in resh if len(set(str(n))) == 3] == [192]
bez_9 = [(a, b, c) for a in range(1, 10) for b in range(0, 200) for c in D if 28 * a == 2 * b + 5 * c and a <= 2]
assert sorted(bez_9) == sorted(stroki) and len(bez_9) == 8
assert [b for _, b, _ in stroki if b > 9] == [14, 28, 23, 18, 13]
s_nulem = [t for t in product(D, repeat=3) if 28 * t[0] == 2 * t[1] + 5 * t[2]]
assert len(s_nulem) == 4 and (0, 0, 0) in s_nulem

# короткие обходы: перебор по сумме цифр s — сколько произведений 16 · s пришлось бы проверить
s_perebor = [s for s in range(1, 28) if 100 <= 16 * s <= 999]
print("перебор по сумме цифр: проверок", len(s_perebor))
assert len(s_perebor) == 21
print("OK")
