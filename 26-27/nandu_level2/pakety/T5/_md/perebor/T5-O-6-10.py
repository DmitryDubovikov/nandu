"""Условия на опознание T5-O-6 … T5-O-10: ответы полным перебором и строки таблиц «Выпиши по порядку»."""
from itertools import permutations, product
from math import isqrt, prod


def kv(n):
    return isqrt(n) ** 2 == n


print("T5-O-6")
L = (6, 8, 9, 12)
print(" а) пятая лента при 8, 12, 6, 8:", [x for x in L if kv(8 * 12 * 6 * 8 * x)])
print(" б) способов:", sum(kv(prod(t)) for t in product(L, repeat=5)), "из", len(L) ** 5)
print(" чисел на пятой для каждой четвёрки:",
      {sum(kv(prod(t) * x) for x in L) for t in product(L, repeat=4)})
for d in L:
    p = 6 * 6 * 6 * d
    print(" таблица 6, 6, 6,", d, {x: isqrt(p * x) if kv(p * x) else "нет" for x in L})

print("T5-O-7")
nom = sorted(int("".join(p)) for p in permutations("023578", 4) if p[0] != "0")
print(" всего номеров", len(nom))
print(" а) на север:", sum(n % 2 == 0 for n in nom))
print(" б) ночных:", sum(n % 5 == 0 for n in nom))
print(" в) ночных на юг:", sum(n % 5 == 0 and n % 2 == 1 for n in nom))
for d in (0, 2, 3, 5, 7, 8):
    g = [n for n in nom if n % 10 == d]
    print(" последняя", d, "номеров", len(g), "первые", g[:4])

print("T5-O-8")
st = [t for t in product(range(10), repeat=3)
      if (50000 + 1000 * t[0] + 800 + 10 * t[1] + t[2]) % 3 == 0]
raz = [t for t in st if len(set(t)) == 3]
print(" а)", len(st), " б)", len(raz))
for w in ((0, 0, 2), (0, 1, 1), (1, 2, 2)):
    print(" мир", w, *(sum(tuple(sorted(v % 3 for v in t)) == w for t in s) for s in (st, raz)))
for t in st[:5]:
    print(" таблица", f"5{t[0]}8{t[1]}{t[2]}", t, tuple(v % 3 for v in t))

print("T5-O-9")
n, pok = 5, []
for _ in range(500):
    pok.append(n)
    n = 2 * n if 2 * n <= 44 else 2 * n - 44
i = next(i for i in range(500) if pok[i] in pok[:i])
print(" начало", pok[:i + 1])
print(" первый повтор: показ", i + 1, "снимок", pok[i], "впервые был показ", pok.index(pok[i]) + 1)
print(" а) не показаны:", 44 - len(set(pok)), " б) 500-й показ:", pok[499])

print("T5-O-10")
print(" а) 150 пакетов:", 84 * 150, "бусин, остаток", 84 * 150 % 270)
print(" б) (пакетов, платьев):", [(x, 84 * x // 270) for x in range(201, 250) if 84 * x % 270 == 0])
print(" наименьшее число пакетов:", next(x for x in range(1, 999) if 84 * x % 270 == 0))
