"""Глава 5: коробка афиш. Прогон вперёд, единственность, ответы ловушек."""
from fractions import Fraction as F

def run(b, base='rest', maxd=1000):
    """Дни (утром, расклеил, осталось, отдал) до пустой коробки или None, если процесс невозможен.
    base = 'rest' — 1/5 от остатка после расклейки (условие), 'morning' — 1/5 от утреннего числа (ловушка)."""
    days, m = [], b
    for n in range(1, maxd):
        s = 4 * n
        if m < s: return None
        r = m - s
        q = r if base == 'rest' else m
        if q % 5 or q // 5 > r: return None
        days.append((m, s, r, q // 5))
        m = r - q // 5
        if m == 0: return days
    return None

def good(b, base='rest'):
    d = run(b, base)
    return d if d and len({x[1] + x[3] for x in d}) == 1 else None

N = 20000
sol = [b for b in range(1, N + 1) if good(b)]
assert sol == [4, 64], sol                     # 4 — один день; в условии названы дни 1, 2 и 3
sol3 = [b for b in sol if len(good(b)) >= 3]
assert sol3 == [64]
days = good(64)
assert days == [(64, 4, 60, 12), (48, 8, 40, 8), (32, 12, 20, 4), (16, 16, 0, 0)]
assert sum(x[1] for x in days) == 40 and sum(x[3] for x in days) == 24
print(f'ok: из 1…{N} афиш годится только 64 (и вырожденное 4: один день, а в условии названы дни 1, 2, 3)')
print('ok: дни (утром, расклеил, осталось, отдал):', days, '; расклеил 40, отдал 24')

def lin(a1, b1, c1, a2, b2, c2):
    """a·b + b·d = c, два уравнения."""
    D = a1 * b2 - a2 * b1
    return None if D == 0 else (F(c1 * b2 - c2 * b1, D), F(a1 * c2 - a2 * c1, D))
f = F(1, 5)
# верно: 4 + (b−4)/5 = d; 8 + (b−d−8)/5 = d
assert lin(f, -1, 4 * f - 4, f, -1 - f, 8 * f - 8) == (64, 16)
# 1/5 от утреннего числа в оба дня
assert lin(f, -1, F(-4), f, -1 - f, F(-8)) == (80, 20)
w = good(80, 'morning')
assert w and len(w) == 4 and good(80) is None
print('ok: ловушка «1/5 от утреннего числа» → 80 афиш, по 20 в день, её собственный прогон сходится:', w)
# утро дня 2 без отданных: b − 4
assert lin(f, -1, 4 * f - 4, f, -1, 12 * f - 8) is None
print('ok: ловушка «утро дня 2 = b − 4» → система без решений')
# в день 2 доля от утреннего b − d, а в день 1 верно
t = lin(f, -1, 4 * f - 4, f, -1 - f, F(-8))
assert t == (104, 24) and good(104) is None
print('ok: ловушка «в день 2 доля от b − d» →', *t)
print('ok: ловушки вопроса б): 16 (за один день), 64 (все афиши), 24 (отдал) ≠ 40')
