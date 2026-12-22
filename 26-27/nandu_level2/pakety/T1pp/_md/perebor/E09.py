"""Глава 9: бак с водой в теплице. Прогон по одному действию до конца, сверка приёма и ловушек."""
KRUG = [('долив', 6), ('огурцы', -9), ('помидоры', -11), ('перцы', -4)]

def progon(v, krug=KRUG, skip=False):
    """Возвращает (литров в конце, действий, счёт по действиям, история). skip — ловушка: один раз пропустить невыполнимый полив."""
    k, done, cnt, hist = 0, 0, {n: 0 for n, _ in krug}, [v]
    while True:
        n, ch = krug[k % len(krug)]
        if v + ch < 0:
            if not skip: return v, done, cnt, hist
            skip = False; k += 1; continue
        v += ch; done += 1; cnt[n] += 1; hist.append(v); k += 1

v, done, cnt, hist = progon(246)
assert (v, done, cnt['огурцы']) == (9, 54, 14)
assert cnt == {'долив': 14, 'огурцы': 14, 'помидоры': 13, 'перцы': 13}
assert hist[:9] == [246, 252, 243, 232, 228, 234, 225, 214, 210] and hist[52:] == [12, 18, 9]
assert min(hist) >= 0 and all(hist[i + 4] == hist[i] - 18 for i in range(len(hist) - 4))
print('ok: прогон 54 действий, в конце 9 л, огурцы 14 раз; строка дня x + 4 = строка дня x − 18 для всех дней')

def priem(start):
    n, r = divmod(start, 18)
    d = 0
    for _, ch in KRUG:
        if r + ch < 0: break
        r += ch; d += 1
    return r, 4 * n + d, n + (d >= 2)
for s in range(0, 2001):
    a, b, c, _ = progon(s)
    assert priem(s) == (a, b, c['огурцы']), s
print('ok: приём (деление на 18 с остатком + неполный круг) совпал с прогоном для каждого начала от 0 до 2000 л')

verno = (9, 54, 14)
lov = {'остановиться на остатке': (246 % 18, 4 * 13, 13)}
n, r = divmod(246, 24)                       # долив забыт при подсчёте круга
r2, d = r, 0
for _, ch in KRUG:
    if r2 + ch < 0: break
    r2 += ch; d += 1
lov['круг 24 л вместо 18'] = (r2, 4 * n + d, n + (d >= 2))
# помидоры пропущены, перцы политы, потом стоп
lov['помидоры пропущены, политы перцы'] = (9 - 4, 55, 14)
for k, t in lov.items():
    assert t != verno and t[0] != 9 and t[1] != 54
    print('ok: ловушка', k, '⇒', t)
