"""T4-O-1, бильярдные шары: полный перебор всех 10! расстановок прямо по условию."""
from itertools import permutations, combinations
from collections import Counter
NUM = range(1, 11)
good, total = [], 0
# места по кругу: угол, середина, угол, середина, …; сторона i = места 2i, 2i+1, 2i+2
for p in permutations(NUM):
    total += 1
    if (p[0] + p[1] + p[2] == 14 and p[2] + p[3] + p[4] == 14 and p[4] + p[5] + p[6] == 14
            and p[6] + p[7] + p[8] == 14 and p[8] + p[9] + p[0] == 14):
        good.append(p)
sides = [(2 * i, 2 * i + 1, (2 * i + 2) % 10) for i in range(5)]
cnt = Counter(j for s in sides for j in s)
assert total == 3628800
# список: углы входят по два раза, середины по одному
assert all(cnt[j] == (2 if j % 2 == 0 else 1) for j in range(10))
# первая формула
assert sum(NUM) == 55 and 5 * 14 == 70 and 70 - 55 == 15
assert good and all(5 * 14 == 55 + sum(g[::2]) and sum(g[::2]) == 15 for g in good)
sets = {tuple(sorted(g[::2])) for g in good}
assert sets == {(1, 2, 3, 4, 5)} == {s for s in combinations(NUM, 5) if sum(s) == 15}
assert len(good) == 10
# все способы — повороты и отражения одного
g = good[0]
orb = {tuple(h[(2 * t + d) % 10] for d in range(10)) for t in range(5) for h in (g, tuple(g[-d % 10] for d in range(10)))}
assert orb == set(good)
print('расстановок:', total, '| ответ:', len(good), '| наборы в углах:', sets)
for g in good:
    print('  углы', g[::2], 'середины', g[1::2])
