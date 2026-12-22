from itertools import permutations
L = sorted({''.join(p) for p in permutations('22479')})
n = lambda s: sum(x.startswith(s) for x in L)
print('а)', len(L), {d: n(d) for d in '2479'})
print('б)', L[39], '| место в блоке 7:', [x for x in L if x[0] == '7'].index(L[39]) + 1)
print('в)', L.index('49227') + 1, {s: n(s) for s in ('42', '47', '49')})
print('начала 72, 74, 79, 722, 724, 729:', [n(s) for s in ('72', '74', '79', '722', '724', '729')])
for s in ('724', '47', '49'):
    print(s, [x for x in L if x.startswith(s)])
print('начала блоков:', {d: [x for x in L if x[0] == d][:7] for d in '2479'})
for i in range(1, 5):
    g = [x for x in L if x[0] == '4' and x[i] == '7']
    print('блок 4, 7 стоит цифрой', i + 1, sorted(g, key=lambda x: x.index('9')))
# ловушки: две 2 разные; в каждом блоке по 12 номеров; забыт + 1
print('ловушка а)', len(list(permutations('22479'))))
b, m = divmod(40 - 1, 12)
print('ловушка б)', [x for x in L if x[0] == '2479'[b]][m])
print('ловушка в)', sum(x < '49227' for x in L))
