"""T2ppp-O-7: EM, MH, HT, TR с шагом 1/2 см; данные и ответы — по координатам; ни одно данное не лишнее."""


def sh(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2


def P(*p):
    return sum(abs(p[i][0] - p[i - 1][0]) + abs(p[i][1] - p[i - 1][1]) for i in range(len(p)))   # стороны вдоль осей


DANNYE = {  # длины в половинах сантиметра
    '3EH = 5HR': lambda em, mh, ht, tr: 3 * (em + mh) == 5 * (ht + tr),
    'HT = 2TR': lambda em, mh, ht, tr: ht == 2 * tr,
    'EM = TR': lambda em, mh, ht, tr: em == tr,
    'P(MHTJ) = 108': lambda em, mh, ht, tr: 2 * (mh + ht) == 216,
}


def tochki(em, mh, ht, tr):
    a, b = em + mh, ht + tr
    return dict(E=(0, b), M=(em, b), H=(a, b), T=(a, tr), R=(a, 0), W=(em, 0), V=(0, 0), J=(em, tr))


def otvety(bez=None):
    D = [v for k, v in DANNYE.items() if k != bez]
    out = set()
    for mh in range(1, 121):
        for ht in ([108 - mh] if bez != 'P(MHTJ) = 108' else range(2, 41, 2)):
            for tr in range(1, 61):
                for em in range(1, 61):
                    if ht > 0 and all(g(em, mh, ht, tr) for g in D):
                        t = tochki(em, mh, ht, tr)
                        f = lambda s: [t[q] for q in s]
                        assert sh(*f('EHRV')) == sh(*f('EMWV')) + sh(*f('MHTJ')) + sh(*f('JTRW'))
                        out.add((sh(*f('EHRV')) / 4, P(*f('JTRW')) / 2))
    return out


assert otvety() == {(1215, 90)}, otvety()
for k in DANNYE:
    r = otvety(k)
    assert len({u for u, _ in r}) > 1 or len({v for _, v in r}) > 1, 'лишнее данное: ' + k
t = tochki(9, 36, 18, 9)                                                 # x = TR = 9, длины в см
assert P(*[t[q] for q in 'MHTJ']) == 2 * (4 * 9 + 2 * 9) == 108          # первая формула
print('ok: x = 9, S(EHRV) = 1215, P(JTRW) = 90; решение одно, лишних данных нет')
