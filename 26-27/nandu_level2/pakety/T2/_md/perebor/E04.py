"""Глава 4: точки в координатах, каждое данное и ответы, единственность (длины с шагом 1/2 см), лишних данных нет."""
from math import dist, isclose
P = lambda *p: sum(dist(p[i], p[i - 1]) for i in range(len(p)))
H = [i / 2 for i in range(1, 91)]
PERP = lambda p, q, r: (p[0] - q[0]) * (r[0] - q[0]) + (p[1] - q[1]) * (r[1] - q[1]) == 0


def tochki(ab, ah, bc, de, d, e):
    """d, e — доли AB, на которых стоят DE и FG: 0 < e < d < 1."""
    X, Y = ab * d, ab * e
    return dict(A=(0, 0), B=(ab, 0), C=(ab, bc), D=(X, bc), E=(X, bc + de), F=(Y, bc + de), G=(Y, ah), H=(0, ah), K=(0, bc))


DANO = [lambda t: dist(t['A'], t['B']) == 2 * dist(t['A'], t['H']), lambda t: dist(t['B'], t['C']) == 5,
        lambda t: dist(t['D'], t['E']) == 6, lambda t: isclose(P(*(t[c] for c in 'ABCDEFGH')), 90)]


def otvety(bez=None, doli=((.6, .25),)):
    out = set()
    for ab in H:
        for ah in H:
            if bez != 0 and ab != 2 * ah or bez != 3 and ab + ah != 45: continue
            for bc in (H if bez == 1 else [5]):
                for de in (H if bez == 2 else [6]):
                    if bc + de >= ah: continue
                    for d, e in doli:
                        t = tochki(ab, ah, bc, de, d, e)
                        if all(g(t) for i, g in enumerate(DANO) if i != bez):
                            out.add((round(P(*(t[c] for c in 'ABCK')), 6), dist(t['F'], t['G'])))
    return out


# чертёж главы
t = dict(A=(0, 0), B=(30, 0), C=(30, 5), D=(18, 5), E=(18, 11), F=(8, 11), G=(8, 15), H=(0, 15), K=(0, 5))
s = 'ABCDEFGH'
assert all(g(t) for g in DANO) and all(PERP(t[s[i - 1]], t[s[i]], t[s[(i + 1) % 8]]) for i in range(8))
assert t['C'][1] == t['D'][1] == t['K'][1] and t['K'][0] < t['D'][0] < t['C'][0] and 0 < t['K'][1] < t['H'][1]
assert P(*(t[c] for c in s)) == P(t['A'], t['B'], (30, 15), t['H'])
assert (P(*(t[c] for c in 'ABCK')), dist(t['F'], t['G'])) == (70, 4)
# ступеньки любой ширины дают один ответ
doli = [(i / 20, j / 20) for i in range(2, 20) for j in range(1, i)]
assert otvety(None, doli) == {(70, 4)}
k = [len(otvety(i)) for i in range(4)]
print('ответов без одного данного:', k)
assert min(k) > 1
print('ok: периметр ABCK 70 см, FG = 4 см; решение единственное при любой ширине ступенек')
