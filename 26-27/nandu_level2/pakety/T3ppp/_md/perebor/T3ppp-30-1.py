# T3ppp-30-1: лестница снежной горки, 20 кирпичей, четыре ступени, каждая следующая выше предыдущей.
from itertools import product
from collections import Counter
S = 20
allw = [t + (S - sum(t),) for t in product(range(0, S + 1), repeat=3) if S - sum(t) >= 0]
good = [t for t in allw if t[0] >= 1 and t[0] < t[1] < t[2] < t[3]]
print('N =', len(good))
print('миры x1:', sorted(Counter(t[0] for t in good).items()))
print('миры (x1, x2):', sorted(Counter(t[:2] for t in good).items()))
for t in good: print(t)
print('ловушка «не ниже» вместо «выше»:', sum(1 <= a <= b <= c <= d for a, b, c, d in allw))
print('ловушка разные высоты в любом порядке:', sum(min(t) >= 1 and len(set(t)) == 4 for t in allw))
print('ловушка ступень 0 разрешена:', sum(a < b < c < d for a, b, c, d in allw))
