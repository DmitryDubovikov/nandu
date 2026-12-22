"""T2ppp-O-9: щит p × q, сцена FNTV из 4 × 3 щитов, помост — трапеция ERNF высоты h; площади — по координатам."""
from fractions import Fraction as F


def sh(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def figura(p, q, e, h, sdvig=F(2)):
    """Точки: F = (0, 0), FN вдоль оси x; ER параллельна FN, sdvig — где начинается ER."""
    return dict(F=(0, 0), N=(4 * p, 0), T=(4 * p, 3 * q), V=(0, 3 * q), E=(sdvig, -h), R=(sdvig + e, -h))


def S(t, s):
    return sh(*(t[b] for b in s))


chetv = [F(k, 4) for k in range(1, 161)]


def otvety(p=5, q=2, e=16, dolya=F(3, 5)):
    """Все пары (высота, S(VTE)); dolya=None — без сравнения площадей. h — по сетке 1/4 м."""
    out = set()
    for h in chetv:
        t = figura(p, q, e, h)
        if dolya is None or S(t, 'ERNF') == dolya * S(t, 'FNTV'):
            out.add((h, S(t, 'VTE')))
    return out


assert otvety() == {(4, 100)}, otvety()
t = figura(5, 2, 16, F(4))
assert S(t, 'FNTV') == 12 * 5 * 2 == 20 * 6 == 120                                  # двенадцать щитов
assert S(t, 'ERNF') == F(20 + 16, 2) * 4 == F(3, 5) * (20 * 6) == 72                # первая формула
assert len({S(figura(5, 2, 16, F(4), F(d, 2)), 'VTE') for d in range(0, 9)}) == 1   # сдвиг ER вдоль прямой ответов не меняет
bez = lambda **vary: set().union(*(otvety(**{k: v}) for k, vs in vary.items() for v in vs))
polov = [F(k, 2) for k in range(1, 41)]
assert len(bez(p=polov)) > 1 and len(bez(q=polov)) > 1 and len(bez(e=polov)) > 1 and len(otvety(dolya=None)) > 1
print('ok: высота ERNF = 4, S(VTE) = 100; решение одно, лишних данных нет')
