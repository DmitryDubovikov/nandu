"""T2ppp-O-1: стороны лежачей и стоячей детали с шагом 1/2 см; чертёж, данные и ответы — по координатам."""
from fractions import Fraction as F
per = lambda r: 2 * (r[2] - r[0] + r[3] - r[1])
area = lambda r: (r[2] - r[0]) * (r[3] - r[1])


def chertezh(w, l, v, d):
    """Лежачие детали l × w (пять в столбце), стоячие v × d (по две слева и справа); None — если не сложились."""
    if 5 * w != 2 * d: return None
    H = 2 * d
    det = [(x, y, x + v, y + d) for x in (0, v + l) for y in (0, d)] + [(v, i * w, v + l, (i + 1) * w) for i in range(5)]
    fig = (0, 0, 2 * v + l, H)
    for i, a in enumerate(det):
        assert fig[0] <= a[0] < a[2] <= fig[2] and fig[1] <= a[1] < a[3] <= fig[3]
        assert all(min(a[2], b[2]) <= max(a[0], b[0]) or min(a[3], b[3]) <= max(a[1], b[1]) for b in det[i + 1:])
    assert len(det) == 9 and sum(map(area, det)) == area(fig)
    return per(fig), area((v, 0, fig[2], H)), per(det[-1])         # P(ERSV), S(JRSN), P(лежачей детали)


def otvety(ravny=True, perimetr=True):
    out = set()
    for w2 in range(1, 60):
        for l2 in range(w2 + 1, 80):
            w, l = F(w2, 2), F(l2, 2)
            for v2 in ([w2] if ravny else range(1, 30)):
                d = l if ravny else 5 * w / 2
                r = chertezh(w, l, F(v2, 2), d)
                if r and (not perimetr or r[2] == 42): out.add(r[:2])
    return out


assert otvety() == {(114, 630)}, otvety()
assert len(otvety(ravny=False)) > 1 and len(otvety(perimetr=False)) > 1
w, l = 6, 15
assert 5 * w == 2 * l and 2 * (w + l) == 42                          # первая формула
print('ok: деталь 6 × 15, P(ERSV) = 114, S(JRSN) = 630; решение одно, лишних данных нет')
