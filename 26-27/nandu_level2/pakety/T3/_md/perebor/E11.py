# Глава 11 учебника Т3: эстафета, шесть бегунов на этапы 1–6.
# Ана бежит на первом или на последнем этапе; Мати бежит раньше Томаса (не обязательно прямо перед ним).
# Перебор «в лоб»: все порядки шести бегунов, отбор по условиям.
from itertools import permutations

RUN = ['Ана', 'Бето', 'Дора', 'Луис', 'Мати', 'Томас']

def stage(p, name):            # этап бегуна (1..6) в расстановке p: p[i] бежит этап i + 1
    return p.index(name) + 1

def ok(p):
    return stage(p, 'Ана') in (1, 6) and stage(p, 'Мати') < stage(p, 'Томас')

allp = list(permutations(RUN))
good = [p for p in allp if ok(p)]
print('N(расстановок) =', len(good))
assert len(good) == 120

# 1. N(этапов для Аны)
ana = sorted({stage(p, 'Ана') for p in good})
print('этапы Аны:', ana)
assert ana == [1, 6]

# 2. N(этапов для Мати и Томаса) при Ане на этапе 1 и на этапе 6
for a in (1, 6):
    pairs = sorted({(stage(p, 'Мати'), stage(p, 'Томас')) for p in good if stage(p, 'Ана') == a})
    free = [s for s in range(1, 7) if s != a]
    groups = [(m, [t for (mm, t) in pairs if mm == m]) for m in free]
    lens = [len(g) for _, g in groups]
    print(f'Ана на этапе {a}: группы по этапу Мати', groups, 'длины', lens, 'всего', len(pairs))
    assert len(pairs) == 10 and lens == [4, 3, 2, 1, 0]
    # на каждой паре этапов братья стоят одним способом
    for (m, t) in pairs:
        ways = {(p[m - 1], p[t - 1]) for p in good if stage(p, 'Ана') == a and stage(p, 'Мати') == m and stage(p, 'Томас') == t}
        assert ways == {('Мати', 'Томас')}

# 3. N(порядков Бето, Доры, Луиса) — одинаково при любых этапах Аны, Мати, Томаса
counts = {}
for p in good:
    key = (stage(p, 'Ана'), stage(p, 'Мати'), stage(p, 'Томас'))
    counts[key] = counts.get(key, 0) + 1
assert set(counts.values()) == {6} and len(counts) == 20
# список для Аны на 1, Мати на 2, Томаса на 3: группы по бегуну на самом раннем из этапов 4, 5, 6
rest = sorted(tuple(x for x in p if x not in ('Ана', 'Мати', 'Томас')) for p in good
              if (stage(p, 'Ана'), stage(p, 'Мати'), stage(p, 'Томас')) == (1, 2, 3))
gr = {f: [r[1:] for r in rest if r[0] == f] for f in ('Бето', 'Дора', 'Луис')}
print('порядки Бето, Доры, Луиса:', gr)
assert [len(v) for v in gr.values()] == [2, 2, 2]

print('сборка 2 · 10 · 6 =', 2 * 10 * 6)
assert 2 * 10 * 6 == len(good)

# Ловушки
t1 = len([p for p in allp if stage(p, 'Ана') in (1, 6)])                    # переставлять Мати и Томаса
t2 = len([p for p in allp if stage(p, 'Ана') in (1, 6) and stage(p, 'Томас') == stage(p, 'Мати') + 1])  # «прямо перед»
t3 = len([p for p in good if stage(p, 'Ана') == 1])                         # Ана только на этапе 1
print('ловушки: переставлять братьев', t1, '; «прямо перед»', t2, '; Ана только на этапе 1', t3)
assert (t1, t2, t3) == (240, 48, 60)
print('OK')
