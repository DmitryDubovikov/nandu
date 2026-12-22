# Перебор «в лоб» к задаче T3-70-2 учебника Т3 (бирка щенка в питомнике).
# Знаки: буквы Б, Г, Д, Ж, цифры 2, 4, 6, 8, значки ★, ♥; код из 4 разных знаков, порядок важен;
# в коде есть буква, цифра и значок; код кончается цифрой; в коде есть ★.
from itertools import permutations

LET = ['Б', 'Г', 'Д', 'Ж']
DIG = ['2', '4', '6', '8']
SYM = ['★', '♥']
ALL = LET + DIG + SYM


def has(c, group):
    return any(x in group for x in c)


def ok(c, need_let=True, need_dig=True, need_sym=True):
    return ((not need_let or has(c, LET)) and (not need_dig or has(c, DIG))
            and (not need_sym or has(c, SYM)) and c[3] in DIG and '★' in c)


allc = list(permutations(ALL, 4))
codes = [c for c in allc if ok(c)]
N = len(codes)
print('всего четвёрок разных знаков:', len(allc))
print('N(кодов) =', N)
assert N == 528

# Рамка главы 10: какие условия «одна или больше» следуют из других
base = [c for c in allc if c[3] in DIG and '★' in c]        # только «кончается цифрой» и «есть ★»
print('коды без буквы при остальных условиях, например:', ''.join(next(c for c in base if not has(c, LET))))
assert any(not has(c, LET) for c in base)                    # условие про буквы не следует
assert all(has(c, DIG) for c in base)                        # про цифры следует
assert all(has(c, SYM) for c in base)                        # про значки следует
assert [c for c in base if has(c, LET)] == codes

# 1. N(цифр на месте 4), N(мест для ★)
d4 = sorted({c[3] for c in codes})
pst = sorted({c.index('★') + 1 for c in codes})
print('цифры на месте 4:', d4, '⇒', len(d4))
print('места для ★:', pst, '⇒', len(pst))
assert len(d4) == 4 and pst == [1, 2, 3]

# 2. N(заполнений свободных мест) — одно и то же при любой цифре и любом месте ★
fill = {}
for c in codes:
    key = (c[3], c.index('★'))
    fill.setdefault(key, []).append(tuple(x for i, x in enumerate(c) if i != 3 and x != '★'))
sizes = {k: len(v) for k, v in fill.items()}
print('заполнений свободных мест по (цифра на месте 4, место ★):', sorted(set(sizes.values())))
assert set(sizes.values()) == {44}
for d in ['8', '2']:
    rest = [x for x in ALL if x not in (d, '★')]
    print(f'{d} на месте 4 → остаются', ''.join(rest), '; букв', sum(x in LET for x in rest))
    assert len(rest) == 8 and sum(x in LET for x in rest) == 4

# Рамка главы 9: число букв на свободных местах (8 на месте 4, ★ на месте 1)
free = fill[('8', 0)]
for k in range(3):
    cnt = sum(1 for f in free if sum(x in LET for x in f) == k)
    print(f'  букв на свободных местах {k}: заполнений {cnt}')
one = sum(1 for f in free if sum(x in LET for x in f) == 1)
two = sum(1 for f in free if sum(x in LET for x in f) == 2)
zero_all = sum(1 for p in permutations([x for x in ALL if x not in ('8', '★')], 2)
               if not any(x in LET for x in p))
print('N(одна буква) =', one, ' N(две буквы) =', two, ' без букв (не годится) =', zero_all)
assert one == 32 and two == 12 and zero_all == 12
assert sum(1 for f in free if sum(x in LET for x in f) == 0) == 0

# список мира «две буквы»: группы по букве на более левом свободном месте (места 2 и 3)
print('две буквы, 8 на месте 4, ★ на месте 1: группы по букве на месте 2')
for l in LET:
    g = [f for f in free if f[0] == l and f[1] in LET]
    print(' ', l, '→', [f[1] for f in g], len(g))
    assert len(g) == 3

# ловушки
t672 = len([c for c in allc if ok(c, need_let=False)])
print('ловушка «буква будет сама»:', t672)
assert t672 == 672
t672b = 4 * 3 * (2 * 4 * 7)
print('ловушка «буква на одно место, на другое любой из семи»:', t672b)
t432 = len([c for c in codes if '♥' not in c])
print('ловушка «★ — единственный значок»:', t432)
assert t432 == 432
t176 = len([c for c in codes if c[0] == '★'])
print('ловушка «★ на одном определённом месте (1)»:', t176)
assert t176 == 176
print('все проверки прошли')
