"""T1pp-30-2: четыре станка и ящик. Прогон по одной порции, единственность, сверка приёма, ловушки."""
KRUG = [('красный', 8), ('жёлтый', 5), ('зелёный', 13), ('синий', 6)]

def progon(total):
    """Все моменты, когда в ящике ровно total деталей: (последний станок, порций, деталей жёлтого)."""
    v, k, yellow, hist, res = 0, 0, 0, [0], []
    while v < total:
        n, p = KRUG[k % 4]
        v += p; k += 1; yellow += p * (n == 'жёлтый'); hist.append(v)
        if v == total: res.append((n, k, yellow))
    return res, hist

res, hist = progon(749)
verno = ('жёлтый', 94, 120)
assert res == [verno]
assert hist[:9] == [0, 8, 13, 26, 32, 40, 45, 58, 64] and hist[92:] == [736, 744, 749]
print('ok: прогон 94 порций, 749 деталей встречается ровно один раз:', verno)

def priem(total):
    q, r = divmod(total, 32)
    if r == 0: return ('синий', 4 * q, 5 * q)
    s = 0
    for i, (n, p) in enumerate(KRUG):
        s += p
        if s == r: return (n, 4 * q + i + 1, 5 * (q + (i >= 1)))
    return None
for t in range(1, 3001):
    r, _ = progon(t)
    assert r == ([priem(t)] if priem(t) else []), t
print('ok: приём (деление на 32 с остатком + неполный круг) совпал с прогоном для каждого итога от 1 до 3000')

lov = {'остаток 13 принят за порцию зелёного': ('зелёный', 4 * 23 + 1, 5 * 23),
       'номер последнего станка по порядку круга, зелёный третий': ('зелёный', 4 * 23 + 3, 5 * 24)}
for k, t in lov.items():
    assert t[0] != verno[0] and t[1] != verno[1]
    print('ok: ловушка', k, '⇒', t)
assert 5 * 23 != verno[2] and 4 * 23 != verno[1]
print('ok: ловушка «только целые круги» ⇒ 92 порции и 115 деталей жёлтого')
