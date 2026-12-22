# R4: 5 · блокноты + 3 · ручки = 61, количества от 0.
r = [(b, p) for b in range(62) for p in range(62) if 5 * b + 3 * p == 61]
assert r == [(2, 17), (5, 12), (8, 7), (11, 2)]
assert [61 - 5 * b for b in range(6)] == [61, 56, 51, 46, 41, 36]
print("N =", len(r), r)
