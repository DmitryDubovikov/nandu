# E08: A от 10 до 9999, 2A той же длины, 3A длиннее, сумма цифр 9.
from collections import Counter
L = lambda n: len(str(n)); S = lambda n: sum(map(int, str(n)))
R = range(10, 10000)
dl = [a for a in R if L(2 * a) == L(a) < L(3 * a)]
for k in (2, 3, 4):
    z = [a for a in dl if L(a) == k]
    assert z == list(range(z[0], z[-1] + 1)); print("длина", k, "границы", z[0], z[-1])
ok = [a for a in dl if S(a) == 9]
print("ответ:", len(ok), "по длине:", dict(Counter(map(L, ok))))
for k in (2, 3, 4):
    for f in "34":
        w = [a for a in ok if L(a) == k and str(a)[0] == f]
        print("длина", k, "первая", f, len(w), w)
        if k == 4: print("   по второй цифре:", dict(Counter(str(a)[1] for a in w)))
print("отсечены границей:", [a for a in R if S(a) == 9 and str(a)[0] == "3" and a not in ok])
for f in range(1, 10):
    print("первая цифра", f, "2A:", 20 * f, "-", 2 * (10 * f + 9), " 3A:", 30 * f, "-", 3 * (10 * f + 9))
print("ловушка «все с первой 3 и 4»:", sum(S(a) == 9 and str(a)[0] in "34" for a in R))
print("ловушка «без условия на 3A»:", sum(S(a) == 9 and L(2 * a) == L(a) for a in R))
print("ловушка «только четырёхзначные»:", sum(a > 999 for a in ok))
