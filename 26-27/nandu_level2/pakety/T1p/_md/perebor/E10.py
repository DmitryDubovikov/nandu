from fractions import Fraction as F
def rashod(L): return F(1, 2) * L + 22, F(5, 8) * L + 3, F(3, 8) * L + 45
ok = [L for L in range(8, 200001, 8) if rashod(L)[0] < rashod(L)[1] < rashod(L)[2] and max(rashod(L)) <= L]
assert ok == [160], ok
a, b, v = rashod(160)
assert (a, b, v) == (102, 103, 105) and all(q.denominator == 1 for q in (F(160, 2), F(160 * 5, 8), F(160 * 3, 8)))
assert rashod(8 * 19)[0] == rashod(8 * 19)[1] == 98 and rashod(8 * 21)[1] == rashod(8 * 21)[2] == 108
print('ok: рулон', ok[0], 'м; израсходовали', a, b, v, '; осталось у Виктора', 160 - v)
