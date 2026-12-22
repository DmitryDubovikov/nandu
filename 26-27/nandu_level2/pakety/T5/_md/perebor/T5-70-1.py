"""T5-70-1 — код от шкатулки: ABC * 6 = DB0C. Перебор всех четвёрок цифр."""
from itertools import product

def ok(a, b, c, d):
    return (100*a + 10*b + c) * 6 == 1000*d + 100*b + c

vse = [q for q in product(range(10), repeat=4) if ok(*q)]
otvet = [q for q in vse if q[0] >= 1 and q[3] >= 1]
print("Ответ:", len(otvet))
for a, b, c, d in otvet:
    print(f"  код {a}{b}{c}{d}: {a}{b}{c} * 6 = {(100*a+10*b+c)*6}")

# уравнение (*) равносильно равенству на всех 10000 четвёрках
assert all(ok(a, b, c, d) == (120*a + c == 200*d + 8*b)
           for a, b, c, d in product(range(10), repeat=4))
print("(*) 120A + C = 200D + 8B равносильно равенству: да")
print("C:", sorted({q[2] for q in otvet}), "; цифры, кратные 8:", [x for x in range(10) if x % 8 == 0])
for c in (0, 8):
    print(f"C = {c}: B по остатку", [b for b in range(10) if (b - c//8) % 5 == 0],
          "; миры", {b: [(q[0], q[3]) for q in otvet if q[1:3] == (b, c)]
                     for b in sorted({q[1] for q in otvet if q[2] == c})})
print("15A = 25D:", [(a, d) for a in range(1, 10) for d in range(1, 10) if 15*a == 25*d])
print("Таблица 3A = 5D + 1 (D, 5D + 1, A):")
for d in range(1, 10):
    v = 5*d + 1
    print("  ", d, v, "больше 27" if v > 27 else v // 3 if v % 3 == 0 else "нет")
print("Ловушка «первая цифра 0»:", len(vse), [q for q in vse if q not in otvet])
print("Ловушка «при C = 8 только B = 1»:", len([q for q in otvet if not (q[2] == 8 and q[1] == 6)]))
print("Ловушка «A делится на 25»:", len([q for q in otvet if q[1] not in (0, 1)]))
print("Если бы разные буквы были разными цифрами:", len([q for q in otvet if len(set(q)) == 4]))
