"""T2ppp-O-2: стороны большого и малого квадрата с шагом 1/2 см; площади и периметр — по координатам."""
from fractions import Fraction as F
area = lambda r: (r[2] - r[0]) * (r[3] - r[1])


def chertezh(b, m, m0):
    """b — большой квадрат, m — закрашенный малый, m0 — незакрашенный малый; малые стоят у середин внешних сторон."""
    kv = lambda x, y, s: (x, y, x + s, y + s)
    bz = [kv(i * b, j * b, b) for i in (0, 2, 4) for j in (0, 1)]
    b0 = [kv(i * b, j * b, b) for i in (1, 3) for j in (0, 1)]
    gor = lambda i, s: [kv(i * b + (b - s) / 2, y, s) for y in (-s, 2 * b)]
    mz = [q for i in (1, 3) for q in gor(i, m)] + [kv(x, j * b + (b - m) / 2, m) for x in (-m, 5 * b) for j in (0, 1)]
    mn = [q for i in (0, 2, 4) for q in gor(i, m0)]
    return bz, b0, mz, mn


def perimetr(det):
    """Периметр фигуры: сумма периметров деталей минус два раза каждый общий отрезок."""
    p = sum(2 * (r[2] - r[0] + r[3] - r[1]) for r in det)
    for i, a in enumerate(det):
        for q in det[i + 1:]:
            dx, dy = min(a[2], q[2]) - max(a[0], q[0]), min(a[3], q[3]) - max(a[1], q[1])
            assert not (dx > 0 and dy > 0), 'наложение'
            if dx == 0 and dy > 0: p -= 2 * dy
            if dy == 0 and dx > 0: p -= 2 * dx
    return p


def otvety(ravny=True, chetyre=True, ploshad=True, bmax=40):
    out = set()
    for b2 in range(1, bmax):
        for m2 in range(1, b2):
            b, m = F(b2, 2), F(m2, 2)
            if chetyre and 4 * m * m != b * b: continue
            if ploshad and 6 * b * b + 8 * m * m != 1568: continue
            for m02 in ([m2] if ravny else range(1, b2)):
                bz, b0, mz, mn = chertezh(b, m, F(m02, 2))
                assert (len(bz), len(b0), len(mz), len(mn)) == (6, 4, 8, 6)
                assert sum(map(area, bz + mz)) == 6 * b * b + 8 * m * m          # первая формула
                out.add((sum(map(area, b0 + mn)), perimetr(bz + b0 + mz + mn)))
    return out


assert otvety() == {(1078, 392)}, otvety()
assert len(otvety(ravny=False)) > 1 and len(otvety(ploshad=False)) > 1
# без «четыре малых = один большой»: 6b² + 8m² = 1568 при любом b от √(1568/14) до √261 — ответы разные
def bez_chetyre(b):
    m = ((1568 - 6 * b * b) / 8) ** .5
    assert 0 < m < b
    return round(4 * b * b + 6 * m * m, 6), round(14 * b + 28 * m, 6)
assert bez_chetyre(14) == (1078, 392) and bez_chetyre(13) != bez_chetyre(14)
print('ok: большой 14, малый 7; незакрашенная часть 1078, периметр 392; решение одно, лишних данных нет')
