"""Глава 9, второй пример: робот, лоток и мешок с карандашами. Прямой прогон, начало повтора, приём, ловушки."""
def progon(t, tray=31, bag=340, porog=9):
    """Список строк (лоток, мешок) от строки 0 до строки t."""
    h = [(tray, bag)]
    for _ in range(t):
        if tray < porog:
            assert bag >= 12
            tray, bag = tray + 12, bag - 12
        else:
            assert tray >= 6
            tray -= 6
        h.append((tray, bag))
    return h

h = progon(76)
assert h[76] == (7, 52)
assert h[:9] == [(31, 340), (25, 340), (19, 340), (13, 340), (7, 340), (19, 328), (13, 328), (7, 328), (19, 316)]
print('ok: прогон 76 минут: в лотке', h[76][0], 'в мешке', h[76][1])

povtor = lambda i, p: all(h[j + p][0] == h[j][0] and h[j + p][1] == h[j][1] - 12 for j in range(i, len(h) - p))
nachalo = [(p, next((i for i in range(20) if povtor(i, p)), None)) for p in range(1, 4)]
assert nachalo == [(1, None), (2, None), (3, 2)]
print('ok: самый короткий круг 3 минуты, повтор начинается со строки 2, раньше повтора нет')

def priem(t, start=2):
    q, r = divmod(t - start, 3)
    return (h[start + r][0], h[start + r][1] - 12 * q)
assert all(priem(t) == h[t] for t in range(2, 77))
print('ok: приём совпал с прогоном для каждой минуты от 2 до 76')

lov = {'круги от строки 0': priem(76, 0), 'неполный круг забыт': priem(74)}
assert lov['круги от строки 0'] == (25, 40)
for k, v in lov.items():
    assert v != h[76], k
    print('ok: ловушка', k, '⇒', v)

peresyp = sum(a[1] != b[1] for a, b in zip(h, h[1:]))
assert (peresyp, 76 - peresyp) == (24, 52) and 7 + 52 + 52 * 6 == 31 + 340
print('ok: пересыпаний 24, укладок 52, всего карандашей 371')
