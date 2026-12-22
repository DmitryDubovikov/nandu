G = [n for n in range(1000, 2100) if n % 6 == 0 and str(n).count('8') == 1]
print('N =', len(G))
A = [n for n in G if n < 2000]
B = [n for n in G if n >= 2000]
print('N(1000–1999) =', len(A), '| N(2000–2099) =', len(B), B)
for m in (1, 2, 3):
    W = [n for n in A if str(n)[m] == '8']
    print(f'8 на месте {m + 1}:', len(W))
    svob = [i for i in (1, 2, 3) if i != m]
    z = {}
    for n in W:
        z.setdefault(tuple(int(str(n)[i]) % 3 for i in svob), []).append(n)
    for r in sorted(z):
        print('  остатки', r, len(z[r]), *z[r])
for m in range(1, 4):
    print('первые числа с одной 8 на месте', m + 1, [n for n in range(1000, 2000) if str(n).count('8') == 1 and str(n)[m] == '8'][:4])
w2 = sum(str(n)[1] == '8' for n in A)
print('ловушка «миры равны»:', 3 * w2 + len(B))
print('ловушка «без 2000–2099»:', len(A))
print('ловушка «хотя бы один раз»:', sum(n % 6 == 0 and '8' in str(n) for n in range(1000, 2100)), '| 1788 кратно 6:', 1788 % 6 == 0)
