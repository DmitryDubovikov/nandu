"""Глава 4, клуб настольных игр: перебор численностей четырёх групп.
«Только го» и «ни одного» условием не определены; ответы а), б), в) одинаковы во всех раскладках."""
from fractions import Fraction as F
M = 400   # граница числа всех членов клуба
rask = []
for a in range(M + 1):                  # только шахматы
    for b in range(M + 1 - a):          # оба
        if b != 18 or (a + b) * F(3, 8) != b: continue
        for g in range(M + 1 - a - b):          # только го
            for n in range(M + 1 - a - b - g):  # ни одного
                if (a + b + g + n) * F(40, 100) == a + b: rask.append((a, b, g, n))
otv = {(a + b, a + b + g + n, a) for a, b, g, n in rask}
assert otv == {(48, 120, 30)}, otv
assert {g + n for a, b, g, n in rask} == {72} and len(rask) == 73
print('ok', 'шахматы 48, всех 120, только шахматы 30; раскладок', len(rask), '(«только го» + «ни одного» = 72)')
