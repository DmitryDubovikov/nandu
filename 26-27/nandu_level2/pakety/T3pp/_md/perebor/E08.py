from itertools import product
C = (2, 3, 5, 7, 8)
A = list(product(C, repeat=3))
G = [t for t in A if (100*t[0] + 10*t[1] + t[2]) % 3 == 0]
print('N =', len(G))
z = {}
for t in G:
    z.setdefault(tuple(d % 3 for d in t), []).append(''.join(map(str, t)))
for r in sorted(z):
    print(r, len(z[r]), *z[r])
raz = sum(len(v) for r, v in z.items() if len(set(r)) == 3)
odin = sum(len(v) for r, v in z.items() if len(set(r)) == 1)
print('записей', len(z), '| остатки 0, 1, 2 в любом порядке:', raz)
print('числа 22_:', [(f'22{d}', 4 + d, (4 + d) % 3 == 0) for d in C])
print('ловушка «3 на конце»:', sum(t[2] == 3 for t in A))
print('ловушка «остатки одинаковые»:', odin)
print('ловушка «без повторов»:', sum(len(set(t)) == 3 for t in G))
