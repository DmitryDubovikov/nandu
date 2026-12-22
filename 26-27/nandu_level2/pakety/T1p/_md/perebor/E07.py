from fractions import Fraction as F
total = 72
# перебор всех троек (белые, красные, синие) с суммой 72
sol = [(w, r, total - w - r) for w in range(total + 1) for r in range(total + 1 - w)
       if F(w) == F(1, 2) * r and total - w - r == 3 * r]
assert sol == [(8, 16, 48)], sol
print('ok', sol)
