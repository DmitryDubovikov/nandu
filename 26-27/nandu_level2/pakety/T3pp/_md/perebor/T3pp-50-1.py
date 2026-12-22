# T3pp-50-1: каталог марок: четырёхзначные из 1–7 с разными цифрами, от меньшего к большему
from itertools import permutations
L = sorted(int(''.join(p)) for p in permutations('1234567', 4))
n = lambda s: sum(str(x).startswith(s) for x in L)
print('а)', len(L), 'б)', L[429], 'в)', L.index(5316) + 1)
for d in '1234567':
    b = [x for x in L if str(x)[0] == d]
    print('начало', d, len(b), b[:4], b[-1], 'места', L.index(b[0]) + 1, L.index(b[-1]) + 1)
print({s: n(s) for s in ('12', '123', '127', '41', '42', '43', '45', '51', '52')})
print('блок 45:', [x for x in L if x // 100 == 45][:10])
print('блок 53:', [x for x in L if x // 100 == 53][:3])
print('ловушки:', 7 ** 4, [x for x in L if x // 100 == 43][9], sum(x < 5316 for x in L))
assert (len(L), L[429], L.index(5316) + 1) == (840, 4532, 523)
