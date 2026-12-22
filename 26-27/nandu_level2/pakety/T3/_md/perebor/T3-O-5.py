# T3-O-5: пять скворечников 1–5, три краски (К, Ж, З), каждая краска хотя бы на одном скворечнике.
# Перебор «в лоб»: все 3^5 раскрасок, отбор по условию.
from itertools import product

COL = 'КЖЗ'  # порядок красок в списке: красная, жёлтая, зелёная
ALL = list(product(COL, repeat=5))  # product идёт как словарь в порядке К, Ж, З
good = [r for r in ALL if set(r) == set(COL)]
print('ответ N =', len(good))
assert len(good) == 150

# Таблица «Выпиши по порядку»: первые шесть строк и каких красок нет
name = {'К': 'красной', 'Ж': 'жёлтой', 'З': 'зелёной'}
expect = [
    ('ККККК', 'жёлтой и зелёной', 'нет'),
    ('ККККЖ', 'зелёной', 'нет'),
    ('ККККЗ', 'жёлтой', 'нет'),
    ('КККЖК', 'зелёной', 'нет'),
    ('КККЖЖ', 'зелёной', 'нет'),
    ('КККЖЗ', 'все есть', 'да'),
]
for r, (s, miss, ok) in zip(ALL[:6], expect):
    m = [name[x] for x in COL if x not in r]
    mtxt = ' и '.join(m) if m else 'все есть'
    print(''.join(r), mtxt, 'да' if r in good else 'нет')
    assert ''.join(r) == s and mtxt == miss and ('да' if r in good else 'нет') == ok

# Первая формула: N(всех) − N(без К) − N(без Ж) − N(без З) + N(без К и Ж) + N(без К и З) + N(без Ж и З)
def without(cols):
    return len([r for r in ALL if not (set(r) & set(cols))])
n_all = len(ALL)
singles = [without(x) for x in COL]
doubles = [without('КЖ'), without('КЗ'), without('ЖЗ')]
print('N(всех) =', n_all, 'без одной:', singles, 'без двух:', doubles, 'без трёх:', without(COL))
assert n_all == 243 and singles == [32, 32, 32] and doubles == [1, 1, 1] and without(COL) == 0
assert n_all - sum(singles) + sum(doubles) == len(good)

# Ловушка «не вернуть раскраски без двух красок»: 243 − 96 = 147
assert n_all - sum(singles) == 147
print('OK')
