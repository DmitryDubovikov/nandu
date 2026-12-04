# Перебор «в лоб» к задаче T3-30-1 набора 30 % учебника Т3 (позывной робота).
# Знаки: буквы Б, Д, Ж и цифры 4, 6, 8; позывной из 3 разных знаков, порядок важен;
# хотя бы одна буква, хотя бы одна цифра, начинается с буквы.
from itertools import permutations

LET = ['Б', 'Д', 'Ж']
DIG = ['4', '6', '8']
ALL = LET + DIG


def ok(c):
    return (c[0] in LET
            and any(x in LET for x in c)
            and any(x in DIG for x in c))


codes = [c for c in permutations(ALL, 3) if ok(c)]
N = len(codes)
print('N(позывных) =', N)
assert N == 54

# «хотя бы одна буква» следует из «начинается с буквы»: без него ответ тот же
alt = [c for c in permutations(ALL, 3) if c[0] in LET and any(x in DIG for x in c)]
assert len(alt) == N
print('без требования «хотя бы одна буква» тоже', len(alt))

# 1. N(букв на месте 1)
first = sorted({c[0] for c in codes}, key=ALL.index)
print('буквы на месте 1:', first, '⇒', len(first))
assert len(first) == 3

# список рамки главы 8: что остаётся для мест 2 и 3 при каждой букве
fills = {}
for l in LET:
    rest = [x for x in ALL if x != l]
    fills[l] = [c[1:] for c in codes if c[0] == l]
    print(f'  {l} на месте 1 → остаются {rest}; заполнений мест 2 и 3: {len(fills[l])}')
    assert len(rest) == 5 and sum(x in DIG for x in rest) == 3
assert {len(v) for v in fills.values()} == {18}

# 2. N(заполнений мест 2 и 3) по мирам «число цифр на местах 2 и 3» (при каждой букве)
for l in LET:
    w = {0: 0, 1: 0, 2: 0}
    for f in fills[l]:
        w[sum(x in DIG for x in f)] += 1
    print(f'  {l}: цифр 0 → {w[0]}, 1 → {w[1]}, 2 → {w[2]}')
    assert w == {0: 0, 1: 12, 2: 6}

# список мира «одна цифра» при Б на месте 1: группы по месту цифры
for pos in (1, 2):
    g = [c for c in codes if c[0] == 'Б' and sum(x in DIG for x in c[1:]) == 1 and c[pos] in DIG]
    digs = sorted({c[pos] for c in g})
    lets = sorted({c[3 - pos] for c in g}, key=ALL.index)
    print(f'  Б, цифра на месте {pos + 1}: цифры {digs}, буквы {lets}, строк {len(g)}')
    assert len(g) == 6 and digs == DIG and lets == ['Д', 'Ж']

# список мира «две цифры»: группы по цифре на месте 2
for d in DIG:
    g = [c for c in codes if c[0] == 'Б' and c[1] == d and c[2] in DIG]
    print(f'  Б, на месте 2 цифра {d}: на месте 3 {[c[2] for c in g]}, строк {len(g)}')
    assert len(g) == 2

# ловушки
# 1) цифра на одно из мест 2, 3, на другое — любой из четырёх оставшихся знаков (двойной счёт)
t72 = 0
for l in LET:
    for pos in (1, 2):
        for d in DIG:
            for x in ALL:
                if x not in (l, d):
                    t72 += 1
print('ловушка «цифра + любой из четырёх»:', t72)
assert t72 == 72
# 2) требовать букву ещё и на местах 2 и 3
t36 = len([c for c in codes if any(x in LET for x in c[1:])])
print('ловушка «буква ещё на местах 2 и 3»:', t36)
assert t36 == 36
# 3) не различать порядок знаков на местах 2 и 3
t27 = len({(c[0], frozenset(c[1:])) for c in codes})
print('ловушка «места 2 и 3 без порядка»:', t27)
assert t27 == 27
print('все проверки прошли')
