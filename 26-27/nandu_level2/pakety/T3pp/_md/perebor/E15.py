from itertools import combinations, permutations
# все натуральные числа с убывающими цифрами = непустые наборы цифр, кроме {0}
U = sorted(int(''.join(map(str, sorted(s, reverse=True))))
           for k in range(1, 11) for s in combinations(range(10), k) if s != (0,))
# контроль построения прямым перебором до 10**6
assert [n for n in U if n < 10**6] == [n for n in range(1, 10**6)
        if all(a > b for a, b in zip(str(n), str(n)[1:]))]
L = [n for n in U if n >= 10**6 and n % 5 == 0]
print('ответ:', len(L))
for k in range(7, 11):
    print('цифр', k, ':', sum(len(str(n)) == k for n in L))
print('последние цифры:', {n % 10 for n in L})
print('самое длинное с 5 в конце:', max(n for n in U if n % 10 == 5))
T = {tuple(d for d in range(1, 10) if str(d) not in str(n)): n for n in L if len(str(n)) == 7}
print('троек не взятых:', len(T))
print('первая группа:', [(t, T[t]) for t in sorted(T) if t[:2] == (1, 2)])
print('выборов по одной:', len(list(permutations(range(1, 10), 3))),
      'порядков:', [''.join(p) for p in permutations('123')])
print('пример 1,2,4,6,7,9:', [n for n in L if set(str(n)) == set('1246790')])
print('9 цифр:', [([d for d in range(1, 10) if str(d) not in str(n)][0], n) for n in reversed(L) if len(str(n)) == 9])
print('10 цифр:', [n for n in L if len(str(n)) == 10])
print('ловушка, ровно семь цифр:', sum(len(str(n)) == 7 for n in L))
print('ловушка, без делимости на 5:', sum(n >= 10**6 for n in U))
print('ловушка, порядок не взятых важен:', sum(len(list(permutations(range(9), m))) for m in range(4)))
