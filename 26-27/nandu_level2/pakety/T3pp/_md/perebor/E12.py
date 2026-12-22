from itertools import product
A = list(product((1, 2, 3, 4), repeat=6))
odd = lambda t: sum(d % 2 for d in t)
G = [t for t in A if odd(t) == 2 and odd(t[:3]) == 1]
print('N =', len(G))
F = sorted({t[:3] for t in G})
L = sorted({t[3:] for t in G})
print('первых трёх цифр', len(F), '| последних трёх цифр', len(L), '| совпадают', F == L, '| произведение', len(F) * len(L))
print('начало списка:', *[''.join(map(str, t)) for t in F[:5]])
for m in range(3):
    w = [''.join(map(str, t)) for t in F if t[m] % 2]
    print('нечётная на месте', m + 1, len(w), *w)
print('ловушка «забыть про первые три»:', sum(odd(t) == 2 for t in A))
print('ловушка «последние три любые»:', sum(odd(t[:3]) == 1 for t in A))
print('ловушка «сложить»:', len(F) + len(L))
print('122124 и 124122 годятся:', (1,2,2,1,2,4) in G, (1,2,4,1,2,2) in G)
