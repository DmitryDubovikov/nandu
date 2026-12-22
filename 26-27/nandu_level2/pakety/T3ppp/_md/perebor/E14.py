# E14: билеты в луна-парке, 13r + 9w + 2t + s = 52, каждого вида хотя бы один.
from collections import Counter


def ways(lo_r=1, lo_w=1, lo_t=1, lo_s=1, total=52):
    return [(r, w, t, s) for r in range(lo_r, total + 1) for w in range(lo_w, total + 1)
            for t in range(lo_t, total + 1) for s in range(lo_s, total + 1)
            if 13 * r + 9 * w + 2 * t + s == total]


W = ways()
print('N =', len(W))
print('миры по r:', sorted(Counter(x[0] for x in W).items()))
print('миры по (r, w):', sorted(Counter(x[:2] for x in W).items()))
print('t от и до:', {k: (min(x[2] for x in W if x[:2] == k), max(x[2] for x in W if x[:2] == k))
                     for k in sorted({x[:2] for x in W})})
print('ловушка «билетов в тир может быть 0»:', len(ways(lo_s=0)))
print('ловушка «билетов любого вида может быть 0»:', len(ways(0, 0, 0, 0)))
