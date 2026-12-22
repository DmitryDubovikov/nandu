"""E01: трёхзначные числа меньше 463, все цифры разные."""
from collections import Counter

d = lambda n: [int(ch) for ch in str(n)]
diff = lambda n: len(set(d(n))) == 3
A = [n for n in range(100, 463) if diff(n)]
w1 = [n for n in A if d(n)[0] < 4]
w2 = [n for n in A if d(n)[0] == 4 and d(n)[1] < 6]
w3 = [n for n in A if d(n)[:2] == [4, 6]]
assert len(w1) + len(w2) + len(w3) == len(A)
print("ответ", len(A), "операнды", len(w1), len(w2), len(w3))
print("группы по первой цифре", dict(Counter(n // 100 for n in A)))
print("группы с первой цифрой 1", dict(Counter(n // 10 for n in w1 if n < 200)))
print("12_:", [n for n in A if n // 10 == 12], "19_:", [n for n in A if n // 10 == 19])
print("группы мира 2", dict(Counter(n // 10 for n in w2)))
print("45_:", [n for n in A if n // 10 == 45], "мир 3:", w3)
# ловушки
print("вторая 4 взята, 6 цифр вместо 5:", len(w1) + 6 * 8 + len(w3))
print("463 посчитано:", len([n for n in range(100, 464) if diff(n)]))
print("каждая цифра не больше своей, третья меньше 3:",
      len([n for n in range(100, 1000) if diff(n) and d(n)[0] <= 4 and d(n)[1] <= 6 and d(n)[2] < 3]))
