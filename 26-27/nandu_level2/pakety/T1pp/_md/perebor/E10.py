"""Глава 10: цистерна с бензином, три дня подряд продают долю остатка. Прогон, единственность, ловушки."""
from fractions import Fraction as F
DNI = ['понедельник', 'вторник', 'среда']
DOLI = [F(3, 8), F(1, 6), F(2, 5)]
KONEC = 105

def progon(g):
    """Литры в каждый момент и проданное по дням."""
    m, prod = [F(g)], []
    for d in DOLI:
        prod.append(m[-1] * d); m.append(m[-1] - prod[-1])
    return m, prod

m, prod = progon(336)
assert m == [336, 210, 175, 105] and prod == [126, 35, 70]
assert all(v.denominator == 1 for v in m + prod) and sum(prod) + KONEC == 336
print('ok: прогон', *m, '; продали', *prod, '; все числа целые')

# все начальные количества до 3000 л с шагом 0,01 л
god = [F(s, 100) for s in range(0, 300001) if progon(F(s, 100))[0][-1] == KONEC]
assert god == [336]
print('ok: из всех количеств от 0 до 3000 л с шагом 0,01 л подходит одно:', *god)

p = F(1)
for d in DOLI: p *= 1 - d
assert p == F(5, 16) and KONEC / p == 336
print('ok: приём: доля в момент 4', p, '⇒ сначала', KONEC / p)

assert prod.count(max(prod)) == 1 and DNI[prod.index(max(prod))] == 'понедельник'
print('ok: б) больше всего продали:', DNI[prod.index(max(prod))], max(prod))

s = 1 - sum(DOLI)
q = KONEC / s
assert s == F(7, 120) and q == 1800 != 336
kuski = [q * d for d in DOLI]
assert kuski == [675, 300, 720] and sum(kuski) + KONEC == q
print('ok: ловушка а) сложить доли: осталось', s, '⇒ сначала', q, '; куски', *kuski, '; больше всего:', DNI[kuski.index(max(kuski))])
z = 1
for d in DOLI: z *= d
assert KONEC / z == 4200 != 336
print('ok: ловушка а) перемножить проданные доли:', z, '⇒ сначала', KONEC / z)
j = DOLI.index(max(DOLI))
assert DNI[j] == 'среда' and prod[j] == 70 != max(prod)
print('ok: ловушка б) день с самой большой долей:', DNI[j], prod[j], 'вместо', DNI[prod.index(max(prod))], max(prod))
