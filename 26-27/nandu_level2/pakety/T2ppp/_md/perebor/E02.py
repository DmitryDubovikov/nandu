"""Глава 2: PUWZ из квадратных (q × q) и прямоугольных (d × h) деталей, закрашено 700. Точки в координатах."""
from fractions import Fraction as F
# левая половина верхних трёх рядов: (вид, закрашена); последняя деталь ряда стоит на средней линии
RYADY = [[('П', 1), ('К', 0), ('К', 0), ('П', 1)],
         [('К', 0), ('П', 1), ('К', 0), ('П', 0)],
         [('П', 0), ('К', 1), ('К', 1), ('П', 0)]]
RYADY = [r + r[-2::-1] for r in RYADY]
RYADY += RYADY[::-1]
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def detali(q, d):       # (вид, закрашена, вершины); ряды сверху вниз, высота ряда q
    out = []
    for j, r in enumerate(RYADY):
        x, y = F(0), (5 - j) * F(q)
        for vid, z in r:
            w = F(q if vid == 'К' else d)
            out.append((vid, z, ((x, y), (x + w, y), (x + w, y + q), (x, y + q)))); x += w
    return out
def otvety(q, d):
    t = detali(q, d)
    W, H = max(p[0] for _, _, v in t for p in v), max(p[1] for _, _, v in t for p in v)
    zak = sum(S(*v) for _, z, v in t if z)
    nez = S((0, 0), (W, 0), (W, H), (0, H)) - zak
    return zak, 2 * (W + H), nez, nez / (F(q) * d)
# 1. разрезание: детали не накладываются, сумма площадей = площадь PUWZ, рисунок симметричен
t = detali(5, 10)
kl = [(int(v[0][0]) // 5 + i, int(v[0][1]) // 5, z) for vid, z, v in t for i in range(1 if vid == 'К' else 2)]
assert len({(a, b) for a, b, _ in kl}) == len(kl) == 60 == 10 * 6
assert sum(S(*v) for _, _, v in t) == S((0, 0), (50, 0), (50, 30), (0, 30)) == 1500
zk = {(a, b) for a, b, z in kl if z}
assert zk == {(9 - a, b) for a, b in zk} == {(a, 5 - b) for a, b in zk}
# 2. число закрашенных деталей: по четверти и на средней линии; данное и ответы
P = [v for vid, z, v in t if z and vid == 'П']; K = [v for vid, z, v in t if z and vid == 'К']
vchetv = lambda v: v[1][0] <= 25 and v[0][1] >= 15
nalinii = lambda v: v[0][0] < 25 < v[1][0] or v[0][1] < 15 < v[2][1]
assert (len(P), sum(map(vchetv, P)), sum(map(nalinii, P))) == (10, 2, 2)
assert (len(K), sum(map(vchetv, K)), sum(map(nalinii, K))) == (8, 2, 0)
assert otvety(5, 10) == (700, 160, 800, 16)
# незакрашенную часть и правда можно выложить 16 прямоугольными деталями
def ukladka(m):
    if not m: return []
    a, b = min(m)
    for c in ((a + 1, b), (a, b + 1)):
        if c in m:
            r = ukladka(m - {(a, b), c})
            if r is not None: return [((a, b), c)] + r
    return None
assert len(ukladka(frozenset((a, b) for a, b, z in kl if not z))) == 16
# 3. единственность: q и d по сетке 1/4 см до 30 см
g = [F(i, 4) for i in range(1, 121)]
vse = {(q, d): otvety(q, d) for q in g for d in g if d > q}
assert [k for k, o in vse.items() if k[1] == 2 * k[0] and o[0] == 700] == [(5, 10)]
# 4. лишних данных нет: без «две квадратные = прямоугольная» и без площади каждый ответ не единствен
bez_d = [o for o in vse.values() if o[0] == 700]
bez_s = [o for (q, d), o in vse.items() if d == 2 * q]
assert all(len({o[i] for o in bez_d}) > 1 for i in (1, 2, 3)), bez_d
assert all(len({o[i] for o in bez_s}) > 1 for i in (1, 2))       # в) от размера детали не зависит, а) и б) зависят
# картинка и программа — одна и та же фигура
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vis'))
import E02 as ris2
assert sorted((x, y, w, z) for x, y, w, z in ris2.DET) == sorted((int(v[0][0]) // 5, int(v[0][1]) // 5, 1 if k == 'К' else 2, z) for k, z, v in t)
# покрытие на рисунке: 16 деталей 2 × 1, каждая незакрашенная клетка накрыта ровно один раз
pk = [(x + i, y + j) for x, y, w, h in ris2.POK for i in range(w) for j in range(h)]
assert len(ris2.POK) == 16 and all({w, h} == {1, 2} for _, _, w, h in ris2.POK)
assert sorted(pk) == sorted((a, b) for a, b, z in kl if not z)
print('ok: x = 5, P(PUWZ) = 160, S(незакр.) = 800, деталей 16; решение единственно, лишних данных нет')
