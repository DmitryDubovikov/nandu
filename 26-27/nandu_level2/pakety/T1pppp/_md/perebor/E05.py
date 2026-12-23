"""Глава 5, читатели библиотеки: полный перебор численностей четырёх групп (каждая от 1 до 2000)."""
from fractions import Fraction as F
M = 2000
sol = []
for both in range(1, 84):
    for fan in range(1, 85):
        if both + fan != 84: continue                    # фантастику берут 84 читателя
        for det in range(1, M + 1):
            if (det + both) * F(1, 3) != both: continue  # 1/3 берущих детективы берут ещё и фантастику
            for none in range(1, M + 1):
                n = det + both + fan + none
                if n * F(60, 100) == det + both and n * F(25, 100) == none:
                    sol.append((n, det, both, fan, none))
assert sol == [(240, 96, 48, 36, 60)], sol
n, det, both, fan, none = sol[0]
assert F(60, 100) * F(1, 3) == F(20, 100) == F(both, n) and F(fan, n) == F(15, 100) and F(both + fan, n) == F(35, 100)
assert n * F(60, 100) == 144 and 240 - 144 - 60 == fan
assert 84 / F(15, 100) == 560  # ловушка: 84 принято за 15 %
print('ok', 'всех', n, 'только детективы', det, 'оба', both, 'только фантастика', fan, 'ни одного', none)
