"""T1pp-70-1: мельник и мешки муки. Прогон вперёд, единственность, ответы ловушек."""
from fractions import Fraction as F

def run(b, base='rest'):
    """Дни (утром, отвёз, осталось, продал) до пустого склада или None, если процесс невозможен.
    base = 'rest' — 1/7 от остатка после пекарни (условие), 'morning' — 1/7 от утреннего числа (ловушка)."""
    days, m, n = [], b, 0
    while m:
        n += 1
        if m < 9 * n: return None
        r = m - 9 * n
        q = r if base == 'rest' else m
        if q % 7 or q // 7 > r: return None
        days.append((m, 9 * n, r, q // 7))
        m = r - q // 7
    return days

def good(b, base='rest'):
    d = run(b, base)
    return d if d and len({x[1] + x[3] for x in d}) == 1 else None

N = 5000
sol = [b for b in range(1, N + 1) if good(b)]
assert sol == [9, 324], sol                      # 9 — один день; в условии названы дни 1 и 2
assert [b for b in sol if len(good(b)) >= 2] == [324]
days = good(324)
assert days == [(324, 9, 315, 45), (270, 18, 252, 36), (216, 27, 189, 27), (162, 36, 126, 18), (108, 45, 63, 9), (54, 54, 0, 0)]
assert all(v >= 0 for x in days for v in x) and len(days) == 6 and 324 // 54 == 6
assert [n for n, x in enumerate(days, 1) if 2 * x[3] == x[1]] == [4]
print(f'ok: из 1…{N} мешков годится только 324 (и вырожденное 9: один день, а в условии названы дни 1 и 2)')
print('ok: дни (утром, отвёз, осталось, продал):', days)
print('ok: ответы: а) 324; б) 6; в) день 4, единственный')

def lin(a1, b1, c1, a2, b2, c2):
    """a·b + b·d = c, два уравнения."""
    D = a1 * b2 - a2 * b1
    return None if D == 0 else (F(c1 * b2 - c2 * b1, D), F(a1 * c2 - a2 * c1, D))
f = F(1, 7)
assert lin(f, -1, 9 * f - 9, f, -1 - f, 18 * f - 18) == (324, 54)
assert lin(f, -1, F(-9), f, -1 - f, F(-18)) == (378, 63)
w = good(378, 'morning')
assert w and len(w) == 6 and good(378) is None
print('ok: ловушка «1/7 от утреннего числа» → 378 мешков, по 63 в день, её собственный прогон сходится за 6 дней:', w)
assert [n for n, x in enumerate(w, 1) if 2 * x[3] == x[1]] == []
assert lin(f, -1, 9 * f - 9, f, -1, 27 * f - 18) is None
print('ok: ловушка «утро дня 2 = b − 9» → система без решений')
assert [n for n, x in enumerate(days, 1) if 2 * x[1] == x[3]] == [2]
print('ok: ловушка в) «наоборот» → день 2')
