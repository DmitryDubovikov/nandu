"""T2pp-O-7: каждое данное и ответ по координатам; длины RT, TH, BR, RN, NV перебираются независимо, шаг 1 см."""
from fractions import Fraction as F


def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def P(*p):                                    # все стороны идут по осям
    return sum(abs(p[i][0] - p[i - 1][0]) + abs(p[i][1] - p[i - 1][1]) for i in range(len(p)))


def otvety(bez=None, per=90, M=46):
    """Все пары (длины, ответы) по данным; bez — номер выброшенного данного."""
    out = {}
    d = lambda i, usl: i == bez or usl
    for rt in range(1, M):
        for th in range(1, M):
            if not d(1, 2 * th == 3 * rt): continue
            for br in range(1, M):
                if not d(2, br == 2 * rt): continue
                for rn in range(1, M):
                    if not d(4, rn == th): continue
                    for nv in range(1, M):
                        if not d(3, rn == nv): continue
                        B, E, H, R = (0, br), (rt + th, br), (rt + th, 0), (0, 0)
                        T, W, V, N = (rt, 0), (rt, -rn - nv), (0, -rn - nv), (0, -rn)
                        vse = (B, E, H, T, W, V)
                        if not d(5, P(*vse) == per): continue
                        big, mal = S(B, E, H, R), S(R, T, W, V)
                        assert big + mal == S(*vse)
                        out[rt, th, br, rn, nv] = S(T, H, E) / mal, S(R, T, W, N) / big, S(*vse)
    return out


o = otvety()
assert o == {(6, 9, 12, 9, 9): (F(1, 2), F(9, 20), 288)}, o
x = 3
assert next(iter(o)) == (2 * x, 3 * x, 4 * x, 3 * x, 3 * x)              # первая формула
assert all(len(set(otvety(bez=i).values())) > 1 for i in range(1, 6))   # лишних данных нет
for per in (30, 60, 120):                                             # доли от размера фигуры не зависят
    assert {v[:2] for v in otvety(per=per).values()} == {(F(1, 2), F(9, 20))}
print('ok: x = 3; а) 1/2, б) 9/20, в) 288 см²; решение одно, лишних данных нет')
