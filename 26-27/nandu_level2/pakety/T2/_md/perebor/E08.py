"""Глава 8: край фигуры в координатах, периметр — обходом; все x и все раскладки вырезов по сторонам; каждое данное нужно."""
from fractions import Fraction as F
from itertools import product
def mesta(L, x, k, sdvig=F(1, 2)):
    """k вырезов ширины x на стороне L: между вырезами и до углов остаётся зазор; None — не помещаются.
    До угла не меньше x + зазор, чтобы вырезы соседних сторон не касались (достаточно для примера раскладки)."""
    if k == 0: return []
    z = (L - 2 * x - k * x) / F(k + 1)
    if z <= 0: return None
    return [x + z * (i + 1) + x * i + z * sdvig / 4 * (-1) ** i for i in range(k)]
def krai(W, H, x, k, sdvig=F(0)):
    m = [mesta(L, x, n, sdvig) for L, n in zip((W, H, W, H), k)]
    if None in m: return None
    n, p, v, l = m
    q = [(0, 0)]
    for a in n: q += [(a, 0), (a, x), (a + x, x), (a + x, 0)]
    q.append((W, 0))
    for a in p: q += [(W, a), (W - x, a), (W - x, a + x), (W, a + x)]
    q.append((W, H))
    for a in v[::-1]: q += [(a + x, H), (a + x, H - x), (a, H - x), (a, H)]
    q.append((0, H))
    for a in l[::-1]: q += [(0, a + x), (x, a + x), (x, a), (0, a)]
    return q
def P(q):
    return sum(abs(q[i][0] - q[i - 1][0]) + abs(q[i][1] - q[i - 1][1]) for i in range(len(q)))
def otvety(W=44, H=30, p1=196, p2=232):
    out = set()
    for x2 in range(1, 60):
        x = F(x2, 2)
        q = krai(W, H, x, (1, 1, 1, 1))
        if q is None or (p1 and P(q) != p1): continue
        for k in product(range(1, 5), repeat=4):            # старые вырезы остались: на каждой стороне не меньше одного
            if sum(k) == 4: continue
            for s in (F(0), F(1, 2)):
                q = krai(W, H, x, k, s)
                if q and (not p2 or P(q) == p2): out.add((x, sum(k)))
    return out
r = otvety()
assert r == {(6, 7)}, r
# рисунок условия и рисунок ответа
q = krai(44, 30, 6, (1, 1, 1, 1)); assert P(q) == 196
def krai_m(n, p, v, l, x=6, W=44, H=30):              # раскладка с заданными местами вырезов
    q = [(0, 0)] + [t for a in n for t in ((a, 0), (a, x), (a + x, x), (a + x, 0))] + [(W, 0)]
    q += [t for a in p for t in ((W, a), (W - x, a), (W - x, a + x), (W, a + x))] + [(W, H)]
    q += [t for a in v[::-1] for t in ((a + x, H), (a + x, H - x), (a, H - x), (a, H))] + [(0, H)]
    return q + [t for a in l[::-1] for t in ((0, a + x), (x, a + x), (x, a), (0, a))]
assert P(krai_m([9.5], [14.5], [25], [7.5])) == 196
assert P(krai_m([9.5, 22, 33], [14.5], [9, 25], [7.5])) == 232      # прежние вырезы остались на местах
# семь квадратов рисунка: не касаются друг друга и углов листа
kv = [(9.5, 0), (22, 0), (33, 0), (38, 14.5), (9, 24), (25, 24), (0, 7.5)]
for i, (a, b) in enumerate(kv):
    assert all(max(abs(a - c), abs(b - d)) > 6 for c, d in kv[:i])
    assert all(not (a <= u <= a + 6 and b <= v <= b + 6) for u in (0, 44) for v in (0, 30))
for imya, kw in (('периметр 196', dict(p1=None)), ('периметр 232', dict(p2=None))):
    assert len(otvety(**kw)) > 1, imya
for imya, nab in (('AB', [dict(W=w) for w in range(34, 55)]), ('BC', [dict(H=h) for h in range(20, 41)])):
    assert len(set().union(*(otvety(**kw) for kw in nab))) > 1, imya
print('ok: сторона выреза 6, вырезов 7; без любого данного ответов несколько')
