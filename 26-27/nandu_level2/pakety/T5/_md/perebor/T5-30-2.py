"""T5-30-2: восемь корзин с грибами, одна соседке, остальные бабушке и тёте (у бабушки в 4 раза больше)."""
from itertools import combinations, product

P = [6, 8, 14, 19, 20, 22, 25, 33]
S = sum(P)
print("сумма", S, "=", f"5 · {S // 5} + {S % 5}")
assert S == 147

# полный перебор 3^8: соседке (0), бабушке (1), тёте (2); делимость не используется
razdachi = []
for w in product((0, 1, 2), repeat=len(P)):
    if w.count(0) != 1:
        continue
    s, b, t = ([p for p, v in zip(P, w) if v == k] for k in (0, 1, 2))
    if b and t and sum(b) == 4 * sum(t):
        razdachi.append((s[0], sum(b), sum(t), b, t))
print("все раздачи (соседке, бабушке, тёте, корзины бабушки, корзины тёти):")
for r in razdachi:
    print("  ", *r, "корзин у бабушки:", len(r[3]))
assert {r[:3] for r in razdachi} == {(22, 100, 25)}
assert min(len(r[3]) for r in razdachi) == 5

print("таблица 1: корзина, частное, остаток при делении на 5")
for p in P:
    print("  ", p, p // 5, p % 5, "да" if p % 5 == S % 5 else "нет")

Q = [p for p in P if p != 22]
print("таблица 2: самые большие корзины без корзины соседки")
for n in range(1, 6):
    luchshie = max(combinations(Q, n), key=sum)
    print("  ", n, luchshie[::-1], sum(luchshie), "да" if sum(luchshie) >= 100 else "нет")

print("таблица 3: меньшая корзина тёти, другая, есть ли")
for p in Q:
    print("  ", p, 25 - p, "да" if 25 - p in Q and 25 - p > p else "нет")

print("ловушка «делить на 4»:", [p for p in P if p % 4 == S % 4])
print("ловушка «корзина соседки у бабушки»:",
      [q for n in range(1, 5) for q in combinations(P, n) if sum(q) == 100])
print("ловушка «тёте корзина 25»:", [len(r[3]) for r in razdachi if r[4] == [25]])
