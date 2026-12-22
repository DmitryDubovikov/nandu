"""T2-O-4: точки в координатах, каждое данное и ответы, единственность (длины с шагом 1/2 см), лишних данных нет."""
from math import dist
P = lambda p: sum(dist(p[i], p[i - 1]) for i in range(len(p)))
H = [i / 2 for i in range(1, 81)]
s = 'ABCDEFGHIJ'


def tochki(ab, h, aj, bc, de, d, e, g):
    """d, e, g — абсциссы DE, FG и HI: 0 < g < e < d < ab."""
    return dict(A=(0, 0), B=(ab, 0), C=(ab, bc), D=(d, bc), E=(d, bc + de), F=(e, bc + de), G=(e, h), H=(g, h), I=(g, aj), J=(0, aj))


def pryamye(t):
    v = [t[c] for c in s]
    n = len(v)
    return all((v[i - 1][0] - v[i][0]) * (v[(i + 1) % n][0] - v[i][0]) + (v[i - 1][1] - v[i][1]) * (v[(i + 1) % n][1] - v[i][1]) == 0
               for i in range(n))


DANO = [lambda t: dist(t['A'], t['B']) == 26, lambda t: dist(t['A'], t['J']) == 6, lambda t: abs(P([t[c] for c in s]) - 80) < 1e-9]
otvet = lambda t: (dist(t['B'], t['C']) + dist(t['D'], t['E']) + dist(t['F'], t['G']), dist(t['H'], t['I']))


def otvety(bez=None):
    """Ответы (BC + DE + FG, HI) при разных ступеньках; bez — номер пропущенного данного."""
    out = set()
    for ab in (H if bez == 0 else [26]):
        for h in H:
            for aj in (H if bez == 1 else [6]):
                if aj >= h: continue
                for bc, de in ((4, 5), (1, 2.5), (6, .5), (.5, .5)):
                    if bc + de >= h: continue
                    for d, e, g in ((.75, .5, .25), (.875, .25, .125)):
                        t = tochki(ab, h, aj, bc, de, ab * d, ab * e, ab * g)
                        if all(u(t) for i, u in enumerate(DANO) if i != bez):
                            out.add(otvet(t))
    return out


t = tochki(26, 14, 6, 4, 5, 20, 14, 6)      # чертёж условия
assert [t[c] for c in s] == [(0, 0), (26, 0), (26, 4), (20, 4), (20, 9), (14, 9), (14, 14), (6, 14), (6, 6), (0, 6)]
assert all(u(t) for u in DANO) and pryamye(t) and otvet(t) == (14, 8)
assert P([t[c] for c in s]) == P([(0, 0), (26, 0), (26, 14), (0, 14)])
assert otvety() == {(14, 8)}
k = [len(otvety(i)) for i in range(3)]
print('ответов без одного данного:', k)
assert min(k) > 1
print('ok: BC + DE + FG = 14 см, HI = 8 см; решение единственное при любых ступеньках')
