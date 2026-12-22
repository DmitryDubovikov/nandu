# T3ppp-O-7: 14 серий за шесть дней, каждый день не меньше одной; запись — шесть чисел по дням. Полный перебор.
from itertools import product, combinations

good = [t for t in product(range(1, 15), repeat=6) if sum(t) == 14]
print('N =', len(good))
print('начало списка:', good[:4])
assert good[:4] == [(1, 1, 1, 1, k, 10 - k) for k in range(1, 5)]
G = {tuple(sum(t[:i]) for i in range(1, 6)) for t in good}
assert len(G) == len(good) and G == set(combinations(range(1, 14), 5))
print('N(выборов 5 промежутков из 13) =', len(G))
