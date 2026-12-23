"""Условия на опознание T1ppp-O-1 … T1ppp-O-5: полный перебор по условию, проверка таблиц и первых формул.

python3 26-27/nandu_level2/pakety/T1ppp/_md/perebor/T1ppp-O-1_5.py
"""
from itertools import combinations, permutations


def o1():
    # все расстановки 1..10 по местам: острова A, B, C, D, E и мосты AB, BC, CD, DE, EA
    ans = []
    for p in permutations([n for n in range(1, 11) if n not in (4, 7)]):
        isl = (4, p[0], 7, p[1], p[2])
        br = p[3:]
        sums = {br[i] + isl[i] + isl[(i + 1) % 5] for i in range(5)}
        if len(sums) == 1:
            s = sums.pop()
            assert 5 * s == 55 + sum(isl)
            ans.append((isl, br, s))
    return ans


def o2():
    # начальные числа в вагонах — любые целые от 0 с суммой 190
    ans = []
    for n1 in range(15, 191):
        for n5 in range(9, 191 - n1):
            end = n1 - 15
            if n5 - 9 != end:
                continue
            for n2 in range(191 - n1 - n5):
                for n3 in range(191 - n1 - n5 - n2):
                    n4 = 190 - n1 - n5 - n2 - n3
                    came = (end - n2, end - n3, end - n4)
                    if min(came) < 1 or sum(came) != 24:
                        continue
                    if n2 > n4 and n2 % 2 == 0 and n3 % 5 == 0 and n4 % 3 == 0:
                        assert end == 190 // 5 == 38 and n1 == 38 + 15 and n5 == 38 + 9
                        ans.append((n1, n2, n3, n4, n5))
    return ans


def o3():
    ans = [t for t in combinations(range(0, 51), 5) if sum(t) == 50 and t[0] >= 5 and t[4] <= 13]
    for x, m, ok in [(5, 35, True), (6, 40, True), (7, 45, True), (8, 50, True), (9, 55, False)]:
        assert sum(range(x, x + 5)) == m and (m <= 50) == ok
    assert {t[0] for t in ans} == {5, 6, 7, 8}
    return ans


def o4():
    ans = []
    for n2 in range(46):
        for n3 in range(46 - n2):
            for n4 in range(46 - n2 - n3):
                n6 = 45 - n2 - n3 - n4
                if min(n2, n3, n4, n6) >= 1 and n3 == n6 and 2 * n2 + 3 * n3 + 4 * n4 + 6 * n6 == 137:
                    assert n3 + 2 * n4 + 4 * n6 == 47
                    ans.append((n2, n3, n4, n6))
    assert [2 * 45, 2 * 44 + 3, 2 * 44 + 4, 2 * 44 + 6] == [90, 91, 92, 94]
    return ans


def o5():
    def typed(n):
        s = str(n)
        return int(s[1:] + s[0])

    ans = []
    for n in range(100, 1000):
        A, B, C = map(int, str(n))
        good = B != 0 and typed(n) - n == 234
        formula = B != 0 and 100 * B + 10 * C + A == 100 * A + 10 * B + C + 234
        assert good == formula
        if good:
            ans.append(n)
    assert [(typed(n), typed(n) - n) for n in (111, 112, 113, 114)] == [(111, 0), (121, 9), (131, 18), (141, 27)]
    return ans


for name, f in [('O-1 (острова A–E; мосты AB, BC, CD, DE, EA; S)', o1), ('O-2 (вагоны 1–5)', o2),
                ('O-3 (возрасты)', o3), ('O-4 (N2, N3, N4, N6)', o4), ('O-5 (цена)', o5)]:
    res = f()
    assert res
    print(f'T1ppp-{name}: возможностей {len(res)}')
    for r in res:
        print('   ', r)
print('все проверки прошли')
