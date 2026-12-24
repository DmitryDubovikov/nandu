"""Условия на опознание T1p-O-1…8: перебор целых в указанных границах, все части из условия целые, решение единственно."""
from fractions import Fraction as F
M = 5000
def ints(*v): return all(F(t).denominator == 1 and t >= 0 for t in v)
def one(n, sol, want):
    assert sol == [want], (n, sol[:5]); print('ok', n, want)

# 1. (басы, альты, сопрано)
one('O-1', [(b, a, 75 - a - b) for b in range(1, 76) for a in range(1, 76 - b)
            if F(a, 4) == b and 75 - a - b == 2 * (a + b)], (5, 20, 50))
# 2. (всего, синие, красные)
one('O-2', [(n, n * F(35, 100), n * F(1, 5)) for n in range(1, M)
            if ints(n * F(35, 100), n * F(1, 5)) and n - n * F(35, 100) - n * F(1, 5) == 90], (200, 70, 40))
# 3. (взрослые сальса, дети сальса, дети фламенко), взрослые фламенко = 18
one('O-3', [(p, q, 102 - p - q) for p in range(103) for q in range(103 - p)
            if F(2, 5) * (p + 18) == 18 and F(3, 4) * (18 + 102 - p - q) == 102 - p - q], (27, 21, 54))
# 4. (суббота, воскресенье, деньги)
sat, sun, price = 40 * F(3, 5), 40 * F(7, 10), 30 * F(80, 100)
assert ints(sat, sun, price)
one('O-4', [(sat, sun, sat * 30 + sun * price)], (24, 28, 1392))
# 5. (красные, белые утром)
one('O-5', [(r, w) for r in range(1, 1000) for w in range(20, 2500)
            if 3 * r == r + w and 4 * r == 3 * (r + w - 20)], (12, 24))
# 6. (картофель, морковь)
one('O-6', [(p, c) for p in range(84, 1000) if F(7, 12) * p == 84 for c in range(45, 1000) if F(5, 8) * c == 45], (144, 72))
# 7. (длина дороги, июнь, июль)
one('O-7', [(n, h, s) for n in range(1, M) for h in [n * F(60, 100)] for s in [(n - h) * F(75, 100)]
            if ints(h, s) and h + s == 450], (500, 300, 150))
# 8. (всего, короткие, короткие мультфильмы)
one('O-8', [(n, s, m) for n in range(1, M) for s in [n * F(3, 5)] for m in [s * F(5, 6)]
            if ints(s, m) and m * F(2, 9) == 10], (90, 54, 45))
