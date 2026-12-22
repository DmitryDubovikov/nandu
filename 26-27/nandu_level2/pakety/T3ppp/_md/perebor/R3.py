# R3: показания 00–99 с суммой цифр 6 и 13; проверка t + 1 и 19 − t для всех t.
def pary(t): return [(a, b) for a in range(10) for b in range(10) if a + b == t]
assert pary(6) == [(0, 6), (1, 5), (2, 4), (3, 3), (4, 2), (5, 1), (6, 0)]
assert pary(13) == [(4, 9), (5, 8), (6, 7), (7, 6), (8, 5), (9, 4)]
for t in range(19): assert len(pary(t)) == (t + 1 if t <= 9 else 19 - t)
print("а)", len(pary(6)), "б)", len(pary(13)))
