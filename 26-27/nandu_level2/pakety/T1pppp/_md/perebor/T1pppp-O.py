"""Условия на опознание T1pppp-O-1…6: полный перебор четырёх групп (a — «только первый», b — «оба», c — «только второй»,
d — «ни одного»), все группы целые и положительные; спрошенная величина одна и та же во всех раскладках."""
from fractions import Fraction as F
M = 400                                  # граница группы, которую условие не ограничивает

def four(n):
    """Все раскладки n человек на четыре непустые группы."""
    for a in range(1, n):
        for b in range(1, n - a):
            for c in range(1, n - a - b):
                yield a, b, c, n - a - b - c

def one(name, sol, ask, want, groups=None):
    vals = {ask(*s) for s in sol}
    assert vals == {want}, (name, sorted(vals)[:5])
    if groups: assert sol == [groups], (name, sol[:5])
    print('ok', name, want, f'раскладок: {len(sol)}')

# 1. чемодан, рюкзак
one('O-1', [s for s in four(55) if s[1] == 11 and s[0] == 19 and s[3] == 8], lambda a, b, c, d: c, 17, (19, 11, 17, 8))
assert 19 + 11 + 17 + 8 == 55
# 2. английский, французский; c и d условием не заданы
one('O-2', [(a, b, c, d) for a in range(1, 64) for b in range(1, 64) if a + b == 64 and b == 15
            for c in range(41) for d in range(41)], lambda a, b, c, d: a, 49)
assert 64 - 15 == 49
# 3. борьба, гимнастика; a и c по отдельности не заданы
one('O-3', [s for s in four(90) if s[1] == 12 and s[3] == 31], lambda a, b, c, d: a + c, 47)
assert 90 - 12 - 31 == 47
# 4. бассейн, каток; c и d по отдельности не заданы
s4 = [(a, 16, c, d) for a in range(1, M) if F(2, 7) * (a + 16) == 16 for c in range(1, M) for d in range(1, M)
      if F(1, 4) * (a + 16 + c + d) == a + 16]
one('O-4', s4, lambda a, b, c, d: a + b + c + d, 224)
assert {a + b for a, b, c, d in s4} == {56}
# 5. горы, река
one('O-5', [(a, b, 120 - b, d) for b in range(1, 120) for a in range(1, M) if F(1, 3) * (a + b) == b
            for d in range(1, M) for n in [a + 120 + d]
            if F(45, 100) * n == a + b and F(30, 100) * n == d], lambda a, b, c, d: a + b + c + d, 300, (90, 45, 75, 90))
assert F(45, 100) * F(1, 3) == F(15, 100) and 300 * (F(15, 100) + F(25, 100)) == 120
# 6. торт, мороженое
one('O-6', [s for s in four(70) if s[1] == 9 and s[3] == 4 and s[0] + s[1] == 2 * (s[1] + s[2])],
    lambda a, b, c, d: b + c, 25, (41, 9, 16, 4))
assert (25 - 9) + 9 + (2 * 25 - 9) + 4 == 70
