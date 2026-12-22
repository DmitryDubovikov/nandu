"""Условия на опознание T5-O-1 … T5-O-5: ответы полным перебором и строки таблиц «Выпиши по порядку»."""
from itertools import combinations, product

print("T5-O-1")
al = [12, 15, 19, 21, 23, 24, 30, 41]
print(" альбомов", len(al), "марок", sum(al))
res = {}
for g in al:
    rest = [v for v in al if v != g]
    for t in product(range(3), repeat=len(rest)):
        s = [0, 0, 0]
        for who, v in zip(t, rest):
            s[who] += v
        if s[0] > 0 and s[1] == 2 * s[0] and s[2] == 2 * s[1]:
            parts = [[v for w, v in zip(t, rest) if w == i] for i in range(3)]
            res.setdefault((g, *s), []).append(parts)
print(" (музею, Вера, Боря, Аня): раскладки", res)
print(" таблица", [(v, 2 * v, 4 * v, 7 * v) for v in range(1, 5)])

print("T5-O-2")
def sums(n):
    s = {0}
    for _ in range(n):
        s = {a + b for a in s for b in (1, 3, 5, 7, 9)}
    return s
for n in range(1, 5):
    print(" бросков", n, sorted(sums(n)))
N, P = sums(9), sums(10)
print(" а) пары с суммой 100:", [(a, 100 - a) for a in N if 100 - a in P])
print(" б) (Нора, Пабло):", [(a, 101 - a) for a in N if 101 - a in P and abs(101 - 2 * a) == 3])

print("T5-O-3")
def towers(k, total, lo):  # все наборы k разных высот >= lo с данной суммой
    if k == 0:
        if total == 0:
            yield ()
        return
    h = lo
    while k * h + k * (k - 1) // 2 <= total:
        for r in towers(k - 1, total - h, h + 1):
            yield (h, *r)
        h += 1
allt = list(towers(7, 100, 1))
mx, mn = min(t[-1] for t in allt), max(t[0] for t in allt)
print(" наборов", len(allt))
print(" а)", mx, [t for t in allt if t[-1] == mx][:3])
print(" б)", mn, [t for t in allt if t[0] == mn][:3])
for h in range(7, 11):
    best = max(combinations(range(1, h), 6), key=sum)
    print(" таблица", h, (h, *best[::-1]), h + sum(best))

print("T5-O-4")
print(" (автобус, стоянка):", [(n, 10 * (n // 10 % 10) + n // 100) for n in range(100, 1000)
      if n // 10 % 10 and n == 8 * (10 * (n // 10 % 10) + n // 100)])

print("T5-O-5")
for s, t in ((14, 9450), (22, 5940), (18, 4725)):
    ways = [(i, j) for i in range(15) for j in range(12) if s * 3**i * 5**j == t]
    print(" ", s, "->", t, "(звёзд, корон):", ways or "нет", "| частное", t / s)
print(" таблица", [14 * m for m in (3, 5, 9, 15, 25)])
