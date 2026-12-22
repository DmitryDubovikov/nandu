"""Глава 4 учебника Т5: шкафчики AB и BA, 7 * AB = 4 * BA."""

# Независимый перебор по самим номерам: цифры берутся из записи числа.
otvet = []
for n in range(10, 100):
    m = int(str(n)[::-1])
    if m >= 10 and 7 * n == 4 * m:
        otvet.append((n, m))
print("всего двузначных номеров:", len(range(10, 100)))
print("ответ (Томас, Лола):", otvet)
assert otvet == [(12, 21), (24, 42), (36, 63), (48, 84)]
for n, m in otvet:
    print(f"  {n} * 7 = {n * 7} = {m} * 4 = {m * 4}")

# Каждый ход уравнения равносилен исходному на всех парах цифр.
for a in range(10):
    for b in range(10):
        hody = [
            7 * (10 * a + b) == 4 * (10 * b + a),
            70 * a + 7 * b == 40 * b + 4 * a,
            66 * a + 7 * b == 40 * b,
            66 * a == 33 * b,
            b == 2 * a,
        ]
        assert len(set(hody)) == 1, (a, b)
print("ходы уравнения равносильны на всех 100 парах цифр")

print("таблица A | B = 2A | годится:")
for a in range(10):
    b = 2 * a
    print(" ", a, b, "да" if a >= 1 and b <= 9 else "нет")

print("ловушка A = 2B:", [10 * a + b for a in range(1, 10) for b in range(1, 10) if a == 2 * b],
      "| 21 * 7 =", 21 * 7, ", 12 * 4 =", 12 * 4)
print("ловушка A = 0 разрешено:",
      sum(7 * (10 * a + b) == 4 * (10 * b + a) for a in range(10) for b in range(10)))
print("ловушка B больше 9 разрешено:",
      sum(7 * (10 * a + b) == 4 * (10 * b + a) for a in range(1, 10) for b in range(1, 100)))
