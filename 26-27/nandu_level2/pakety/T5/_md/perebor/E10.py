"""Глава 10, пример: шестерёнки 66 и 180 зубьев. Поворот по одному зубу, без делимости произведений."""
A, B = 66, 180

small = big = 0          # какой зуб каждой шестерёнки стоит в точке сцепления (0 — метка)
turns_s = turns_b = 0
meet, table = [], []
while len(meet) < 6:
    small += 1
    big += 1
    if big == B:
        big, turns_b = 0, turns_b + 1
    if small == A:
        small, turns_s = 0, turns_s + 1
        if turns_s <= 3:
            table.append((turns_s, turns_s * A, turns_b, big))
    if small == 0 and big == 0:
        meet.append((turns_s, turns_b))

print("таблица (оборот, зубьев, целых оборотов большой, остаток):", table)
print("ответ а), б):", meet[0])
print("все встречи по порядку:", meet)
assert table == [(1, 66, 0, 66), (2, 132, 0, 132), (3, 198, 1, 18)]
assert meet[0] == (30, 11)

for m, d in ((66, 180), (33, 90), (11, 30), (1, 30)):
    good = [x for x in range(1, 400) if m * x % d == 0]
    print(f"{m} * x делится на {d}: x =", good[:4])
    assert good == list(range(30, 400, 30))

print("11*10 mod 30 =", 110 % 30, "; 11*15 mod 30 =", 165 % 30)
assert 110 % 30 and 165 % 30 and 66 * 30 == 1980 == 180 * 11
print("ловушки: x = 180 — встреча №", meet.index((180, 66)) + 1, "; x = 90 — встреча №", meet.index((90, 33)) + 1)
