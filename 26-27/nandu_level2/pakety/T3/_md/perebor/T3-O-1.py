# T3-O-1: десять одинаковых наклеек на четыре страницы альбома, пустых страниц нет.
# Перебор «в лоб»: все четвёрки чисел от 0 до 10 с суммой 10, отбор по условию «хотя бы одна».
from itertools import product, combinations
N, P = 10, 4
lay = [t for t in product(range(N + 1), repeat=P) if sum(t) == N]
good = [t for t in lay if min(t) >= 1]
print('ответ N(раскладок) =', len(good))

# строки таблицы «Выпиши по порядку»: страницы 1 и 2 по одной, страница 3 = 1, 2, 3, 4
rows = sorted([t for t in good if t[0] == 1 and t[1] == 1], key=lambda t: t[2])[:4]
print('первые строки:', rows)
assert rows == [(1, 1, 1, 7), (1, 1, 2, 6), (1, 1, 3, 5), (1, 1, 4, 4)]

# ряд с перегородками: перегородка после наклейки s (промежуток s, 1..9)
def gaps(t):
    s, out = 0, []
    for x in t[:-1]:
        s += x
        out.append(s)
    return tuple(out)
print('перегородки у первых строк:', [gaps(t) for t in rows])
G = {gaps(t) for t in good}
assert len(G) == len(good)                                  # разные раскладки — разные места перегородок
assert all(len(set(g)) == 3 and 1 <= min(g) and max(g) <= 9 for g in G)   # не на краю, не две в промежутке
assert G == set(combinations(range(1, N), P - 1))           # любой выбор 3 промежутков из 9 — раскладка
first = len(list(combinations(range(1, N), P - 1)))
print('первая формула N(выборов 3 промежутков из 9) =', first)
assert first == len(good) == 84
print('OK')
