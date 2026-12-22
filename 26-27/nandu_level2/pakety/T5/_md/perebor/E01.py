"""Т5, глава 1: семь подносов с пирожками, один учителям, остальные двум классам (втрое больше)."""
from itertools import product

P = [8, 11, 14, 17, 26, 29, 30]
S = sum(P)
print("сумма", S, "=", f"4 · {S // 4} + {S % 4}")

# полный перебор: каждый поднос — учителям (0), классу A (1) или классу B (2); делимость не используется
otvety = {}
for w in product((0, 1, 2), repeat=len(P)):
    if w.count(0) != 1:
        continue
    t, a, b = ([p for p, v in zip(P, w) if v == k] for k in (0, 1, 2))
    if a and b and sum(b) == 3 * sum(a):
        otvety.setdefault((t[0], sum(a), sum(b)), []).append((a, b))
print("ответы (учителям, меньший класс, больший класс):")
for k, v in otvety.items():
    print("  ", k, "раздачи:", v)
assert list(otvety) == [(11, 31, 93)]

print("таблица: поднос, частное, остаток при делении на 4")
for p in P:
    print("  ", p, p // 4, p % 4, "да" if p % 4 == S % 4 else "нет")

print("два класса вместе:", S - 11, " x =", (S - 11) / 4)
print("ловушка «делить на 3»:", [p for p in P if p % 3 == S % 3])
print("ловушка «само делится на 4»:", [p for p in P if p % 4 == 0])
