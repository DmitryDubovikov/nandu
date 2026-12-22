"""Глава 14: пол EKRW — квадрат 9 м² из четырёх светлых досок шириной x и трёх тёмных шириной 20 см."""
from fractions import Fraction as F


def S(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def pol(a, x, d):
    """Доски по координатам (см): светлая, тёмная, светлая, …; длина каждой a. Возвращает светлые, тёмные, правый край."""
    sv, tm, u = [], [], F(0)
    for i in range(7):
        w = d if i % 2 else x
        (tm if i % 2 else sv).append([(u, F(0)), (u, a), (u + w, a), (u + w, F(0))])
        u += w
    return sv, tm, u


M2 = 100 * 100                      # см² в 1 м²
a = F(300)
sv, tm, kray = pol(a, F(60), F(20))
assert kray == a and len(sv) == 4 and len(tm) == 3
assert {S(p) for p in sv} == {18000} and {S(p) for p in tm} == {6000}
E = [(F(0), F(0)), (F(0), a), (a, a), (a, F(0))]
assert S(E) == 9 * M2 == 90000 == sum(map(S, sv + tm))       # доски стоят встык: дыр и наложений нет
assert sum(map(S, sv)) == 72000 == 300 * 300 - 3 * 20 * 300

# перебор с шагом 1/2 см: сторона до 6 м, ширина тёмной доски до 50 см; светлая — всё, что осталось
g = [F(i, 2) for i in range(1, 1201)]
storona = [t for t in g if t * t == 9 * M2]
assert storona == [300]
assert [x for x in g if pol(a, x, F(20))[2] == a] == [60]


def otv(t, d):                      # ответы а), б) при стороне t и ширине тёмной доски d
    return t * t - 3 * d * t, (t - 3 * d) / 4


assert otv(a, F(20)) == (72000, 60)
bez_ploshchadi = {otv(t, F(20)) for t in g if t > 60}
bez_shiriny = {otv(a, d) for d in g[:100]}
for m in (bez_ploshchadi, bez_shiriny):
    assert all(len({o[i] for o in m}) > 1 for i in (0, 1))
# ловушка: 9 м² = 900 см² дало бы сторону 30 см, а три тёмные доски занимают 60 см
assert 30 * 30 == 900 and 3 * 20 > 30
print('ok: сторона 300 см, x = 60, светлая часть 72000 см²; решение единственно, лишних данных нет')
