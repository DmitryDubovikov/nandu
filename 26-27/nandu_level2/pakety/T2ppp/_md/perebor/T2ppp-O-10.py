"""T2ppp-O-10: HPRV = HP × PR, экран EJSZ = EJ × JS внутри; площади — по координатам, JS — по сетке 1/4 см."""
from fractions import Fraction as F


def sh(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def otvety(hp=14, pr=20, ej=10, ramka=150):
    """Все пары (S(EJSZ), P(EJSZ)); ramka=None — без площади рамки."""
    out = set()
    for k in range(1, 4 * int(pr)):
        js = F(k, 4)
        if ej >= hp or js >= pr: continue                       # экран целиком внутри
        x, y = F(hp - ej) / 2, F(pr - js) / 2
        H, P, R, V = (0, 0), (hp, 0), (hp, pr), (0, pr)
        E, J, S, Z = (x, y), (x + ej, y), (x + ej, y + js), (x, y + js)
        # рамка по кускам: слева, справа, снизу, сверху
        kuski = (sh(H, (x, 0), (x, pr), V) + sh((x + ej, 0), P, R, (x + ej, pr)) +
                 sh((x, 0), (x + ej, 0), J, E) + sh(Z, S, (x + ej, pr), (x, pr)))
        assert kuski == sh(H, P, R, V) - sh(E, J, S, Z)         # первая формула
        if ramka is None or kuski == ramka:
            out.add((sh(E, J, S, Z), 2 * (ej + js)))
    return out


assert otvety() == {(130, 46)}, otvety()
bez = lambda k, vs: set().union(*(otvety(**{k: v}) for v in vs))
assert len(bez('hp', range(11, 31))) > 1 and len(bez('pr', range(11, 41))) > 1 and len(bez('ej', range(1, 14))) > 1
assert len(otvety(ramka=None)) > 1
print('ok: S(EJSZ) = 130, P(EJSZ) = 46; решение одно, лишних данных нет')
