"""T5-50-1: колония бактерий, ночь умножает на 3 или на 7. Перебор всех последовательностей ночей."""
import os
import re
import sys
from itertools import product


def dohodit(start, cel):
    """Все наборы (тёплых, холодных) по всем последовательностям ночей, обход по одной ночи."""
    sloy, naydeno = {(start, 0, 0)}, set()
    while sloy:
        nov = set()
        for x, t, h in sloy:
            for y, t2, h2 in ((x * 3, t + 1, h), (x * 7, t, h + 1)):
                if y == cel:
                    naydeno.add((t2, h2))
                if y < cel:
                    nov.add((y, t2, h2))
        sloy = nov
    return sorted(naydeno)


def razlozhi(n):
    r, p = [], 2
    while n > 1:
        while n % p == 0:
            r.append(p)
            n //= p
        p += 1
    return r


print("первые ночи с 26:")
for k in (1, 2):
    for s in product((3, 7), repeat=k):
        x = 26
        for m in s:
            x *= m
        print("  ", s, x)

for start, cel in ((26, 103194), (20, 97020)):
    print(f"{start} -> {cel}: (тёплых, холодных) = {dohodit(start, cel) or 'НЕТ'};",
          f"частное {cel / start:g} = {razlozhi(cel // start)}; само целевое = {razlozhi(cel)}")

CEL = 89523
vse = {s: dohodit(s, CEL) for s in range(1, CEL) if CEL % s == 0}
vse = {s: v for s, v in vse.items() if v}
# независимо от делимости: прямой обход всех начальных чисел до 1000
pryamo = [s for s in range(1, 1000) if dohodit(s, CEL)]
print(CEL, "=", razlozhi(CEL))
print("все начальные числа:", vse)
print("меньше 1000 прямым обходом:", pryamo, "; меньше 100:", [s for s in pryamo if s < 100])
print("таблица в):")
for h in range(4):
    print("  ", h, [CEL // (7 ** h * 3 ** t) for t in range(3)])
assert len(vse) == 11 and pryamo == [s for s in sorted(vse) if s < 1000]

# сверка текста, если дан путь к md: цепочки, таблицы делений и равенства
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    txt = open(sys.argv[1], encoding="utf-8").read()
    n = 0
    for c in re.findall(r"\d+(?: → \d+)+", txt):
        z = list(map(int, c.split(" → ")))
        assert all(b in (3 * a, 7 * a) for a, b in zip(z, z[1:])), c
        n += 1
    for a, b in re.findall(r"\| число \|(.*)\|\n\|[-|]+\|\n\| делим на \|(.*)\|", txt):
        z, d = [int(x) for x in a.split("|")], [int(x) for x in b.split("|") if x.strip()]
        assert len(z) == len(d) + 1 and all(z[i] == d[i] * z[i + 1] for i in range(len(d))), a
        n += 1
    for r in re.findall(r"\d+(?: [·:=] \d+)+", txt):
        if "=" in r:
            v = {eval(p.replace("·", "*").replace(":", "//")) for p in r.split("=")}
            assert len(v) == 1 or "63 : 5" in r, r
            n += 1
    print("текст сверен, проверок:", n)
