# E02: четырёхзначные числа, цифры разные, сумма 22, делится на 5.
from collections import Counter, defaultdict
C = [str(n) for n in range(1000, 10000)]
ok = [s for s in C if len(set(s)) == 4 and sum(map(int, s)) == 22 and int(s) % 5 == 0]
print("ответ:", len(ok), "по последней цифре:", dict(Counter(s[-1] for s in ok)))
nab = defaultdict(list)
for s in ok:
    nab[s[-1], "".join(sorted(s[:3]))].append(s)
for k in sorted(nab):
    print("на конце", k[0], "набор", k[1], len(nab[k]), nab[k])
F = [f"{n:04d}" for n in range(10000)]
print("ловушка «0 на первом месте»:", sum(len(set(s)) == 4 and sum(map(int, s)) == 22 and s[-1] in "05" for s in F))
print("ловушка «5 на конце и в наборе»:", sum(len(set(s[:3])) == 3 and sum(map(int, s)) == 22 and s[-1] in "05" for s in C))
print("ловушка «только 5 на конце»:", sum(s[-1] == "5" for s in ok))
