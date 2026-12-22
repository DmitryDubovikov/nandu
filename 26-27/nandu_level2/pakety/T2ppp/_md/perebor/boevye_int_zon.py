"""Пять боевых задач интересколяра и зоналя типа Т2‴: короткие решения, проверенные по координатам.

Каждая фигура строится из прямоугольников (x0, y0, x1, y1); проверяется, что детали покрывают фигуру без дыр и
наложений, что данные выполнены, и перебором — что единица измерения одна.
"""
from fractions import Fraction as F

per = lambda r: 2 * ((r[2] - r[0]) + (r[3] - r[1]))
area = lambda r: (r[2] - r[0]) * (r[3] - r[1])


def pokryto(bolshoy, detali):
    """Детали лежат внутри прямоугольника, не накладываются и в сумме дают его площадь."""
    for i, a in enumerate(detali):
        assert bolshoy[0] <= a[0] < a[2] <= bolshoy[2] and bolshoy[1] <= a[1] < a[3] <= bolshoy[3], a
        for b in detali[i + 1:]:
            assert min(a[2], b[2]) <= max(a[0], b[0]) or min(a[3], b[3]) <= max(a[1], b[1]), (a, b)
    assert sum(map(area, detali)) == area(bolshoy)


# инт 2014 №2: 2 больших, 2 средних, 2 малых квадрата; P(среднего) = 56. Ответ: P(фигуры) = 238.
def i14(s):                       # s — сторона малого квадрата; средний 2s (два малых вдоль его стороны)
    m, b = 2 * s, 2 * 2 * s + s   # столбец: средний + средний + малый = сторона большого
    det = [(0, 0, m, m), (0, m, m, 2 * m), (0, 2 * m, s, b), (s, 2 * m, m, b), (m, 0, m + b, b), (m + b, 0, m + 2 * b, b)]
    fig = (0, 0, m + 2 * b, b)
    pokryto(fig, det)
    return per(det[0]), per(fig)
assert [i14(F(s, 4))[1] for s in range(1, 400) if i14(F(s, 4))[0] == 56] == [238]

# инт 2015 №2: квадрат ABCD из 3 равных прямоугольников, P(ABCD) = 72. Ответ: P(прямоугольника) = 48.
def i15(w):                       # w — короткая сторона детали; длинная = 3w (сторона квадрата)
    det = [(i * w, 0, (i + 1) * w, 3 * w) for i in range(3)]
    fig = (0, 0, 3 * w, 3 * w)
    pokryto(fig, det)
    return per(fig), per(det[1])
assert [i15(F(w, 4))[1] for w in range(1, 400) if i15(F(w, 4))[0] == 72] == [48]

# инт 2016 №2: лесенка, 7 квадратов; A = 3 квадрата в длину, B = 5; P(A) = 112. Ответ: P(B) = 168.
def i16(s):
    kv = [(0, 5 * s, s, 6 * s), (0, 4 * s, s, 5 * s), (s, 4 * s, 2 * s, 5 * s)]            # строки 1 и 2
    pr = {}
    for row in range(3, 7):       # строка row: прямоугольник длиной (row − 1) квадратов и квадрат справа
        y = (6 - row) * s
        pr[row] = (0, y, (row - 1) * s, y + s)
        kv.append(((row - 1) * s, y, row * s, y + s))
    assert len(kv) == 7 and all(r[2] - r[0] == r[3] - r[1] == s for r in kv)
    return per(pr[4]), per(pr[6])
assert [i16(F(s, 4))[1] for s in range(1, 400) if i16(F(s, 4))[0] == 112] == [168]

# инт 2024 №2: квадрат ABCD, два больших и два малых равных прямоугольника, AB = 3EF, P(ABCD) = 48.
# Ответ: P(большого) = 32, P(малого) = 20.
def i24(a, w, h):                 # a — сторона квадрата, w — ширина крайних полос, h — высота нижнего малого
    ef = a - 2 * w
    det = [(0, 0, w, a), (a - w, 0, a, a), (w, 0, a - w, h), (w, h, a - w, a)]
    pokryto((0, 0, a, a), det)
    ok = 4 * a == 48 and a == 3 * ef and area(det[2]) == area(det[3])
    return ok, per(det[0]), per(det[2])
res = {i24(12, F(w, 4), F(h, 4))[1:] for w in range(1, 24) for h in range(1, 48) if i24(12, F(w, 4), F(h, 4))[0]}
assert res == {(32, 20)}, res

# зон 2019 №2: ABCD из 4 равных квадратов в ряд, P(ABCD) = 80. Ответ: P(ARPD) = 64, S(ARS) = 96.
def z19(s):
    A, R, S_, P, D = (0, 0), (3 * s, 0), (s, s), (3 * s, s), (0, s)
    fig = (0, 0, 4 * s, s)
    pokryto(fig, [(i * s, 0, (i + 1) * s, s) for i in range(4)])
    tri = abs((R[0] - A[0]) * (S_[1] - A[1]) - (S_[0] - A[0]) * (R[1] - A[1])) / 2
    return per(fig), per((A[0], A[1], P[0], P[1])), tri
assert [z19(F(s, 4))[1:] for s in range(1, 400) if z19(F(s, 4))[0] == 80] == [(64, 96)]
print('инт 2014: 238 · инт 2015: 48 · инт 2016: 168 · инт 2024: 32 и 20 · зон 2019: 64 и 96 — ok')
