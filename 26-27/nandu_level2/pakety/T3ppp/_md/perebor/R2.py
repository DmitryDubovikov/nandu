# R2: шесть букв А (3 песо) и Б (1 песо), вместе 10 песо; группы по месту первой А.
from itertools import product
s = [''.join(w) for w in product('АБ', repeat=6) if sum(3 if c == 'А' else 1 for c in w) == 10]
assert all(w.count('А') == 2 for w in s)
assert [3 * a + (6 - a) for a in range(4)] == [6, 8, 10, 12]
SPISOK = {
    1: "ААББББ АБАБББ АББАББ АБББАБ АББББА", 2: "БААБББ БАБАББ БАББАБ БАБББА",
    3: "ББААББ ББАБАБ ББАББА", 4: "БББААБ БББАБА", 5: "ББББАА"}
for k in range(1, 7):
    assert [w for w in s if w.index('А') + 1 == k] == SPISOK.get(k, "").split(), k
print("N =", len(s), "группы", [len(v.split()) for v in SPISOK.values()]); assert len(s) == 15
