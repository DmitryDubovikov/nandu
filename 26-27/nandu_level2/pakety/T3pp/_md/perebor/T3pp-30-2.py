# T3pp-30-2: четырёхзначные чётные, цифры разные, первые три по возрастанию
from itertools import permutations
D = [tuple(map(int, str(n))) for n in range(1000, 10000)]
G = [d for d in D if len(set(d)) == 4 and d[3] % 2 == 0 and d[0] < d[1] < d[2]]
print('ответ', len(G))
for z in (0, 2, 4, 6, 8):
    w = [d for d in G if d[3] == z]
    print('последняя', z, 'номеров', len(w), 'цифры первых трёх мест', sorted({x for d in w for x in d[:3]}))
for b in (2, 3, 4):
    print('начало 1,', b, [''.join(map(str, d)) for d in G if d[3] == 0 and d[:2] == (1, b)])
v9 = len(list(permutations(range(1, 10), 3)))
v8 = len(list(permutations([1, 3, 4, 5, 6, 7, 8, 9], 3)))
print('выборов по одной', v9, v8, 'порядков', [''.join(p) for p in permutations('123')])
print('ловушка: 0 как остальные', 5 * sum(d[3] == 2 for d in G))
print('ловушка: последняя цифра может повторяться', sum(d[3] % 2 == 0 and d[0] < d[1] < d[2] for d in D))
print('ловушка: без деления на 6', sum(len(set(d)) == 4 and d[3] % 2 == 0 and 0 not in d[:3] for d in D))
