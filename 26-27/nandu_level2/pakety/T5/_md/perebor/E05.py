"""Т5, глава 5: слоёное тесто, складывания вдвое (·2) и втрое (·3)."""
from itertools import product


def puti(start, cel):
    """Все последовательности складываний, дающие ровно cel; ветвь обрывается, когда слоёв больше cel."""
    found, stek, vsego = [], [(start, "")], 0
    while stek:
        n, put = stek.pop()
        vsego += 1
        if n == cel:
            found.append(put)
        for m in (2, 3):
            if n * m <= cel:
                stek.append((n * m, put + str(m)))
    return found, vsego


def razlozhit(n):
    ryad, mn, d = [n], [], 2
    while n > 1:
        while n % d:
            d += 1
        n //= d
        mn.append(d)
        ryad.append(n)
    return ryad, mn


print("таблица «Идеи»:")
for dl in (1, 2):
    for w in product((2, 3), repeat=dl):
        n = 7
        for m in w:
            n *= m
        print("  ", w, n)

for v, start, cel, zhdem in (("а", 7, 3024, True), ("б", 11, 2772, False), ("в", 13, 1152, False)):
    found, vsego = puti(start, cel)
    assert bool(found) == zhdem
    print(f"{v}) {start} -> {cel}:", "да" if found else "нет",
          f"| последовательностей до цели {len(found)}, просмотрено {vsego}")
    print("   ", cel, "=", start, "·", cel // start, "+", cel % start)
    if cel % start == 0:
        print("    разложение частного:", *razlozhit(cel // start))
    print("    разложение самого целевого:", *razlozhit(cel))

put = [7]
for m in (2, 2, 2, 2, 3, 3, 3):
    put.append(put[-1] * m)
assert "2222333" in puti(7, 3024)[0]
print("порядок из ответа а):", put)
print("ловушка а):", "да" if set(razlozhit(3024)[1]) <= {2, 3} else "нет")
print("ловушка б):", "да" if all(2772 % d == 0 for d in (11, 2, 3)) else "нет")
print("ловушка в):", "да" if set(razlozhit(1152)[1]) <= {2, 3} else "нет")
print("врезка: 18 : 5 =", divmod(18, 5))
