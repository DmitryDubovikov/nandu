"""Глава 3, летний лагерь: полный перебор четырёх групп с суммой 60."""
ALL = 60
sol = []
for p in range(ALL + 1):                      # только плавать
    for b in range(ALL + 1 - p):              # оба
        for v in range(ALL + 1 - p - b):      # только верхом
            n = ALL - p - b - v               # ни одного
            if p + b == 25 and b == 7 and v == 11:
                sol.append((p, b, v, n))
assert len(sol) == 1
p, b, v, n = sol[0]
assert min(sol[0]) > 0
assert (p, b, v, n) == (18, 7, 11, 24)
assert n == 60 - 25 - 11 == 24 and p + v == 60 - 7 - 24 == 29
assert 60 - 25 - 11 - 7 == 17                 # ловушка а): «оба» вычтена дважды
assert 25 + 11 == p + b + v == 36             # ловушка б): умеют хотя бы одно из двух
print('ok', 'ни одного', n, 'только одно из двух', p + v, 'группы', sol[0])
