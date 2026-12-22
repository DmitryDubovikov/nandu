from collections import Counter

def numbers(lo, hi, ok):
    return [n for n in range(lo, hi) if set(str(n)) <= set("147") and ok(str(n))]

def neighbours(s):
    return all(x != y for x, y in zip(s, s[1:]))

def total(ns):
    return len(ns), sum(len(str(n)) for n in ns)

L = numbers(10, 100000, neighbours)
print("а), б):", total(L))
for d in range(2, 6):
    W = [n for n in L if len(str(n)) == d]
    print(d, "цифр: чисел", len(W), "цифр", d * len(W),
          "по первой цифре", dict(Counter(str(n)[0] for n in W)), W[:12])
print("6 цифр, начало:", numbers(100000, 150000, neighbours)[:3])
print("ловушка, с однозначными:", total(numbers(1, 100000, neighbours)))
print("ловушка, все цифры разные:", total(numbers(10, 100000, lambda s: len(set(s)) == len(s))))
print("ловушка, все числа по 5 цифр:", len(L) * 5)
