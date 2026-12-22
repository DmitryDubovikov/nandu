# T3ppp-O-5: пятизначные номера, на конце 1 или 2, все цифры разные, сумма цифр 24
from collections import Counter, defaultdict
c = Counter(); sets = defaultdict(Counter)
for n in range(10000, 100000):
    d = [int(x) for x in str(n)]
    if d[-1] in (1, 2) and len(set(d)) == 5 and sum(d) == 24:
        c[d[-1]] += 1
        sets[d[-1]][tuple(sorted(d[:-1], reverse=True))] += 1
for e in (1, 2):
    z = sets[e]
    print('на конце', e, ':', c[e], ' с 0:', sum(v for k, v in z.items() if 0 in k),
          ' без 0:', sum(v for k, v in z.items() if 0 not in k))
    print('  наборы:', sorted(z.items(), reverse=True))
print('N =', sum(c.values()))
