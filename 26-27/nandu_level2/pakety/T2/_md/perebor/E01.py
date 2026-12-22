"""Глава 1: точки в координатах, данные и ответы, единственность (длины с шагом 1/2 до 60 см), ни одно данное не лишнее."""
def P(*p):
    return sum(abs(p[i][0] - p[i - 1][0]) + abs(p[i][1] - p[i - 1][1]) for i in range(len(p)))   # стороны по осям
def S(*p):
    return abs(sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p)))) / 2
def otvety(bez=None):
    """Все (AB, BC, AM, BQ, площадь ABCD, периметр AMND) в см; bez — выброшенное данное."""
    out = []
    for w in range(2, 121):                      # всё в половинах сантиметра
        for h in range(2, 121):
            if bez != '2AB=3BC' and 2 * w != 3 * h: continue
            for m in range(1, w):
                if bez != 'AM=3MB' and m != 3 * (w - m): continue
                for q in range(1, h):
                    if bez != 'Q' and 2 * q != h: continue
                    A, B, C, D, M, N, p, Q = (0, 0), (w, 0), (w, h), (0, h), (m, 0), (m, h), (m, q), (w, q)
                    if bez != 'P' and P(M, B, Q, p) != 84: continue
                    out.append((w / 2, h / 2, m / 2, q / 2, S(A, B, C, D) / 4, P(A, M, N, D) / 2))
    return out
assert otvety() == [(36, 24, 27, 12, 864, 102)]
for bez in ('2AB=3BC', 'AM=3MB', 'Q', 'P'):
    v = otvety(bez)
    assert len({t[4] for t in v}) > 1 and len({t[5] for t in v}) > 1, bez
print('ok: единственное решение, S(ABCD) = 864, P(AMND) = 102; каждое данное нужно')
