"""T1ppp-70-2: покупатели аптеки и пекарни, ABC · 3 = DAB · 2. Полный перебор всех четвёрок цифр."""
from itertools import product

VSE = list(product(range(10), repeat=4))
W = [(A, B, C, D) for A, B, C, D in VSE
     if int(f"{A}{B}{C}") * 3 == int(f"{D}{A}{B}") * 2]          # пока и с A = 0, D = 0
S = [s for s in W if s[0] >= 1 and s[3] >= 1]
for A, B, C, D in S:
    print(f"{A}{B}{C} · 3 = {D}{A}{B} · 2 = {int(f'{A}{B}{C}')*3}")

OTVET = {(5, 0, 0, 7): (500, 750, 1500), (2, 1, 4, 3): (214, 321, 642), (4, 2, 8, 6): (428, 642, 1284)}
assert sorted(S) == sorted(OTVET)
for (A, B, C, D), (m, n, p) in OTVET.items():
    assert m == 100*A + 10*B + C and n == 100*D + 10*A + B and m*3 == n*2 == p

# уравнение (*) равносильно условию
for s in VSE:
    A, B, C, D = s
    assert (s in W) == (280*A + 28*B + 3*C == 200*D)

# таблица C
assert [3*C for C in range(10)] == [0, 3, 6, 9, 12, 15, 18, 21, 24, 27]
assert [3*C % 4 for C in range(10)] == [0, 3, 2, 1, 0, 3, 2, 1, 0, 3]

# таблица D и миры: C -> (r, D, 50·D, 70·A + 7·B, 10·A + B)
assert [50*D for D in range(1, 10)] == [50, 100, 150, 200, 250, 300, 350, 400, 450]
assert [50*D % 7 for D in range(1, 10)] == [1, 2, 3, 4, 5, 6, 0, 1, 2]
MIRY = {0: (0, 7, 350, 350, 50), 4: (3, 3, 150, 147, 21), 8: (6, 6, 300, 294, 42)}
iz_mirov = []
for C, (r, D, s, t, u) in MIRY.items():
    assert 3*C == 4*r and [d for d in range(1, 10) if 50*d % 7 == r] == [D]
    assert s == 50*D and t == s - r and t == 7*u
    iz_mirov.append((u // 10, u % 10, C, D))
assert sorted(iz_mirov) == sorted(OTVET)

# ловушки
assert len([s for s in S if s[2] != 0]) == 2
raznye = [s for s in S if len(set(s)) == 4]
assert len(raznye) == 2 and set(S) - set(raznye) == {(5, 0, 0, 7)}
# DAB записано по порядку букв: 100·A + 10·B + D
assert not [s for s in VSE if s[0] >= 1 and 3*(100*s[0] + 10*s[1] + s[2]) == 2*(100*s[0] + 10*s[1] + s[3])]

# для справки: все пары трёхзначных чисел без общих цифр A и B
pary = [(m, n) for m in range(100, 1000) for n in range(100, 1000) if m*3 == n*2]
assert len(pary) == 284 and pary[0] == (100, 150)

# для сравнения: обход ABC = 2·k, DAB = 3·k
ks = [k for k in range(1, 1000) if 100 <= 2*k <= 999 and 100 <= 3*k <= 999]
assert pary == [(2*k, 3*k) for k in ks]
print("обход через k: значений", len(ks), "от", ks[0], "до", ks[-1])
print("всё сошлось: возможностей", len(S))
