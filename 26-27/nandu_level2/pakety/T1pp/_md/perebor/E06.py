"""Глава 6 учебника Т1″: кубики Тео, Норы и Бруно."""
from fractions import Fraction as F
R, P, Q = 87, 15, 30          # Тео + Бруно сначала; Тео отдал Норе; на сколько у Бруно больше, чем у Норы
half = lambda v: F(v, 2)

def run(t, n, b):
    """Все моменты процесса; None, если действие невыполнимо или количество не целое."""
    if t < P or (n + P) % 2: return None
    h = (n + P) // 2
    return [(t, n, b), (t - P, n + P, b), (t - P, n + P - h, b + h)]

ALL = [(t, n, R - t) for t in range(R + 1) for n in range(1001)]
def ok(s):
    r = run(*s)
    return bool(r) and r[1][2] == r[1][1] + Q and r[2][2] == 3 * (r[2][0] + r[2][1])
sol = [s for s in ALL if ok(s)]
assert sol == [(25, 17, 62)], sol
r = run(*sol[0])
assert r == [(25, 17, 62), (10, 32, 62), (10, 16, 78)] and all(sum(x) == 104 for x in r)
print('ok: начальных раскладов', len(ALL), '— подходит один', sol[0], '; моменты', r)

# каждая строка причёсывания равносильна записанному уравнению
for t, n, b in ALL:
    d = b + half(n + 15) - 3 * ((t - 15) + half(n + 15))
    assert b + half(n + 15) - (3 * (t - 15) + half(3 * (n + 15))) == d
    assert b * 2 + half(n + 15) * 2 - (3 * (t - 15) * 2 + half(3 * (n + 15)) * 2) == 2 * d
    assert 2 * b + (n + 15) - (6 * (t - 15) + 3 * (n + 15)) == 2 * d
    assert 2 * b + n + 15 - (6 * t - 90 + 3 * n + 45) == 2 * d
    assert 2 * b + n + 15 - (6 * t + 3 * n - 45) == 2 * d
    assert (6 * t + 2 * n - 2 * b) - 60 == -2 * d
    assert (3 * t + n - b) - 30 == -d
    assert (6 * t + 3 * n - 45) - (2 * b + n + 15) == -2 * d
    assert (b - n) - 45 == (-n + b) - 45 == b - (n + 45)
    assert (-n + b) - 45 == b - ((n + 15) + 30)
print('ok: строки причёсывания равносильны')

# ловушки: неверное уравнение вместо верного; решения среди всех целых неотрицательных раскладов
e2 = lambda t, n, b: b == n + P + Q
e3 = lambda t, n, b: b + half(n + P) == 3 * ((t - P) + half(n + P))
TR = {
 'на 3 умножены только кубики Тео': (e2, lambda t, n, b: b + half(n + P) == 3 * (t - P) + half(n + P)),
 'b не умножено на 2': (e2, lambda t, n, b: b + (n + P) == 6 * (t - P) + 3 * (n + P)),
 'половина от момента 1': (e2, lambda t, n, b: b + half(n) == 3 * ((t - P) + n + P - half(n))),
 'на 30 больше, чем у Норы в момент 1': (lambda t, n, b: b == n + Q, e3),
}
res = {}
for k, (f, g) in TR.items():
    res[k] = [s for s in ALL if f(*s) and g(*s)]
    assert sol[0] not in res[k]
    print('ok: ловушка', k, '→', res[k] or 'целых неотрицательных решений нет')
assert res['на 3 умножены только кубики Тео'] == [(33, 9, 54)]
assert r[2] != r[0]
