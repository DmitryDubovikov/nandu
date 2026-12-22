"""T1p-70-1, экспонаты музея: перебор целого, все части целые, решение единственно."""
from fractions import Fraction as F
sol = []
for total in range(1, 20001):
    shown = F(3, 8) * total                       # выставлены
    if shown.denominator > 1: continue
    store = total - shown
    pic_store = F(3, 4) * store                   # картины хранилища
    if pic_store != 1170: continue
    for pics in range(1170, total + 1):
        pic_shown = pics - 1170
        if pic_shown != F(40, 100) * pics: continue
        sc_shown = shown - pic_shown              # выставленные скульптуры
        sc_store = store - pic_store
        if sc_shown < 0 or sc_store < 0: continue
        for x in range(0, int(sc_shown) + 1):
            if x + 2 * x + x + 20 == sc_shown:
                sol.append(tuple(map(int, (pics, store, total, x, 2 * x, x + 20))))
                assert all(F(v).denominator == 1 for v in (shown, store, pic_store, pic_shown, sc_shown, sc_store))
                print('выставлены: картин', pic_shown, 'скульптур', sc_shown, '| хранилище: картин', pic_store, 'скульптур', sc_store)
assert sol == [(1950, 1560, 2496, 34, 68, 54)], sol
print('ok', sol[0])
