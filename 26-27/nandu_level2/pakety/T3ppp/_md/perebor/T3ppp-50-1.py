# T3ppp-50-1: корм слонам: тюк сена 15 кг, связка бананов 5 кг, пакет груш 2 кг, всего 75 кг, любого корма может не быть.
from collections import Counter
W = 75
good = [(h, b, p) for h in range(W + 1) for b in range(W + 1) for p in range(W + 1) if 15*h + 5*b + 2*p == W]
print('N =', len(good))
print('миры h:', sorted(Counter(t[0] for t in good).items()))
for h in range(6): print('h =', h, 'b:', [t[1] for t in good if t[0] == h])
print('ловушка любое число пакетов груш:', sum((W - 15*h) // 2 + 1 for h in range(6)))
print('ловушка каждый корм хотя бы один:', sum(min(t) >= 1 for t in good))
print('ловушка без груш забыты:', sum(t[2] > 0 for t in good))
print('груши всегда по пять пакетов:', all(t[2] % 5 == 0 for t in good))
