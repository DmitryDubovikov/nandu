from collections import Counter

LIM = 1200
def ok(n, zero=False, loose=False):
    s = str(n)
    return (zero or '0' not in s) and (s.count('8') >= 1 if loose else s.count('8') == 1)

L = [n for n in range(1, LIM) if ok(n)]
print("ответ:", len(L))
for d in range(1, 5):
    W = [str(n) for n in L if len(str(n)) == d]
    print(d, "цифр:", len(W), "по месту 8:", dict(sorted(Counter(s.index('8') + 1 for s in W).items())), W[:8])
print("811..899 по месту 2:", dict(Counter(str(n)[1] for n in L if 800 <= n < 900)))
print("81..89:", [n for n in L if 80 <= n < 90])
print("4 цифры, 8 на месте 3:", [n for n in L if n > 1179 and n < 1190], "первые две:", {str(n)[:2] for n in L if n > 999})
print("пять цифр, первые:", [n for n in range(10000, 11200) if ok(n)][:3])
print("ловушка, с цифрой 0:", sum(ok(n, zero=True) for n in range(1, LIM)))
print("ловушка, хотя бы одна 8:", sum(ok(n, loose=True) for n in range(1, LIM)))
print("ловушка, без четырёхзначных:", sum(n < 1000 for n in L))
