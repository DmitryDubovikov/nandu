# T3ppp-O-4: батарейки 0,45; 0,90; 2,25; потрачено 13,50; какого-то вида может не быть (считаем в сентаво)
from collections import Counter
c = Counter(b for b in range(31) for s in range(31) for m in range(31) if 45*m + 90*s + 225*b == 1350)
print('миры по числу больших:', dict(sorted(c.items())))
print('N =', sum(c.values()))
