"""Глава 7: точки в координатах, каждое данное и каждый ответ, единственность, нет лишних данных. Сетка 1/2 см, стороны до 60 см."""
from fractions import Fraction as F


def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def tochki(w, h, p, q, v):      # RS, ST, RE, EF, EH
    return dict(R=(0, 0), S=(w, 0), T=(w, h), U=(0, h), E=(p, 0), F=(p + q, 0), G=(p + q, v), H=(p, v))


def ploshchad(t, s):
    return S(*(t[b] for b in s))


# 1. Чертёж ответа: куски без дыр и наложений, данные и ответы
t = tochki(*map(F, (36, 24, 6, 24, 18)))
dl = lambda a, b: abs(t[a][0] - t[b][0]) + abs(t[a][1] - t[b][1])      # отрезки вдоль осей
assert dl('R', 'E') == dl('F', 'S') and 3 * dl('E', 'F') == 2 * dl('R', 'S') and 2 * dl('R', 'S') == 3 * dl('S', 'T')
assert dl('E', 'H') == F(3, 4) * dl('S', 'T') and ploshchad(t, 'UHGT') == 180
assert sum(ploshchad(t, s) for s in ('REHU', 'UHGT', 'FSTG', 'EFGH')) == ploshchad(t, 'RSTU') == 864
assert ploshchad(t, 'REHU') == ploshchad(t, 'FSTG') == 126 and 2 * (dl('E', 'F') + dl('E', 'H')) == 84
x = dl('R', 'S') / 6
assert x == 6 and [dl(*s) / x for s in ('RS', 'ST', 'EF', 'EH', 'RE', 'FS')] == [6, 4, 4, 3, 1, 1]
assert any((dl(*s) / (2 * x)).denominator > 1 for s in ('RE', 'EH'))      # кирпич RS : 3 не подходит

# 2. Перебор: длины в половинках сантиметра; bez — номер выброшенного данного
N = 120


def reshi(bez=None):
    out = set()
    for w in range(3, N + 1):
        for h in range(2, N + 1):
            if bez != 2 and 2 * w != 3 * h: continue
            for q in range(1, w - 1):
                if bez != 1 and 3 * q != 2 * w: continue
                for v in range(1, h):
                    if bez != 3 and 4 * v != 3 * h: continue
                    if bez != 4 and (w + q) * (h - v) != 180 * 8: continue      # S(UHGT) в см² = (w + q)(h − v) : 8
                    for p in range(1, w - q):
                        if bez != 0 and p != w - q - p: continue
                        out.add((w, h, p, q, v))
    return out


otv = lambda r: (ploshchad(tochki(*(F(i, 2) for i in r)), 'REHU'), F(r[3] + r[4]))      # P = 2(q + v) половинок = q + v см
r = reshi()
assert r == {(72, 48, 12, 48, 36)} and {otv(i) for i in r} == {(126, 84)}
dannye = ('RE = FS', '3EF = 2RS', '2RS = 3ST', 'EH = 3/4 · ST', 'S(UHGT) = 180')
for i, d in enumerate(dannye):
    n = {otv(k) for k in reshi(i)}
    assert (126, 84) in n and len(n) > 1, d
    print(f'без «{d}»: разных пар ответов {len(n)}')
print('ok: S(REHU) = 126, P(EFGH) = 84; решение единственно, лишних данных нет')
