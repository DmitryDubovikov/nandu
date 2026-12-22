# T3ppp-O-10: мяч 9, скакалка 4 песо, вместе 750; одного вида может не быть
P = [(m, r) for m in range(751) for r in range(751) if 9 * m + 4 * r == 750]
for m in range(7):
    print('мячей', m, 'осталось', 750 - 9 * m, 'делится на 4:', (750 - 9 * m) % 4 == 0)
print('мячей:', [m for m, r in P])
assert len({m for m, r in P}) == len(P)
assert 9 * 83 <= 750 < 9 * 84
print('N =', len(P))
