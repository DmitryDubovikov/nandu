"""T1pppp-70-1, куры и козы: полный перебор численностей четырёх групп с суммой 375."""
from fractions import Fraction as F
ALL = 375
sol, vse_kury = [], []
for k in range(ALL + 1):                      # только куры
    for b in range(ALL + 1 - k):              # оба
        for g in range(ALL + 1 - k - b):      # только козы
            n = ALL - k - b - g               # ни одного
            if b == 45 and 5 * b == 3 * (g + b):
                if n == k + 20: sol.append((k, b, g, n))
                if n == k + b + 20: vse_kury.append((k, b, g, n))
assert sol == [(140, 45, 30, 160)]
k, b, g, n = sol[0]
assert min(sol[0]) > 0 and sum(sol[0]) == ALL
assert F(45) * F(5, 3) == g + b == 75 and F(75) * F(3, 5) == 45
assert k + b == 185 and k + g == 170 == ALL - b - n
assert 2 * k + 95 == ALL
# ловушки: сравнение со всеми дворами, где держат кур, решений не даёт; 185 + 75 считает «оба» дважды
assert vse_kury == []
assert (k + b) + (g + b) == 260 == k + g + 2 * b
print('ok', 'козы', g + b, 'куры', k + b, 'один вид', k + g, 'группы', sol[0])
