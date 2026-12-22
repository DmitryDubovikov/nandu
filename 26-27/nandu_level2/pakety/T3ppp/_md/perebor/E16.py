# E16: манго 1,75, персик 1,05, банан 0,35, потрачено ровно 14; манго не больше двух. Цены в сотых долях доллара.
from collections import Counter


def ways(max_m, lo=0):
    return [(m, p, b) for m in range(lo, max_m + 1) for p in range(lo, 14) for b in range(lo, 41)
            if 175 * m + 105 * p + 35 * b == 1400]


W = ways(2)
print('N =', len(W))
print('в ценах банана:', 175 / 35, 105 / 35, 35 / 35, 1400 / 35)
print('миры по m:', sorted(Counter(x[0] for x in W).items()))
print('p от и до:', {m: (min(x[1] for x in W if x[0] == m), max(x[1] for x in W if x[0] == m)) for m in range(3)})
print('ловушка «манго сколько угодно»:', len(ways(8)))
print('ловушка «куплены все три вида»:', len(ways(2, 1)))
print('ловушка «мир без манго забыт»:', sum(1 for x in W if x[0] >= 1))
