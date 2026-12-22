"""E13: лента 1..300 слитно, чётные цифры закрашены; самые длинные полоски."""
import re


def poloski(even="02468", nums=range(1, 301)):
    s = "".join(map(str, nums))
    runs = re.findall("[%s]+" % even, s)
    m = max(map(len, runs))
    return m, [r for r in runs if len(r) == m]


m, best = poloski()
print("а) цифр:", m, " б) полосок:", len(best))
print(best)

# куски: чётное число целиком + следующее без последней цифры
for L in (1, 2, 3):
    lens, runs = set(), []
    for n in range(2, 300, 2):
        if len(str(n)) == L:
            assert len(str(n + 1)) == L and str(n)[:-1] == str(n + 1)[:-1]
            k = str(n) + str(n + 1)[:-1]
            lens.add(len(k))
            runs += [len(r) for r in re.findall("[02468]+", k)]
    print("длина числа", L, "кусок", lens, "самая длинная полоска в кусках", max(runs))
print("кусок после 299: 300, полоска", max(map(len, re.findall("[02468]+", "300"))))

for b in "0123456789":
    g = [n for n in range(200, 300, 2) if str(n)[1] == b and set(str(n)) <= set("02468")]
    if g:
        print("место 2 =", b, g, len(g))
assert best == [str(n) + str(n)[:2] for n in range(100, 300) if set(str(n)) <= set("02468")]

print("ловушка: внутри одного числа:",
      max(len(r) for n in range(1, 301) for r in re.findall("[02468]+", str(n))))
print("ловушка: 0 не закрашен:", [(a, len(b)) for a, b in [poloski("2468")]])
print("ловушка: второе число целиком: 3 + 3 =", 3 + 3)
