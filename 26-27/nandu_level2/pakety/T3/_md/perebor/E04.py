# Перебор к главе 4 учебника Т3: табло игрового автомата.
# L — число в левом окошке, R — в правом; оба целые от 4 до 30;
# L хотя бы на 7 больше R; L + R не больше 30.
# Перебор «в лоб»: все пары (L, R), фильтр по условиям.

def ok(L, R, lo_R=4):
    return 4 <= L <= 30 and lo_R <= R <= 30 and L - R >= 7 and L + R <= 30

pairs = [(L, R) for L in range(1, 41) for R in range(1, 41) if ok(L, R)]
print("ответ N(пар) =", len(pairs))

print("миры по R: R | наименьшее L | наибольшее L | сколько")
for R in range(4, 14):
    Ls = sorted(L for (L, r) in pairs if r == R)
    if Ls:
        print(f"  {R} | {Ls[0]} | {Ls[-1]} | {len(Ls)}")
        assert Ls == list(range(Ls[0], Ls[-1] + 1))      # числа подряд
        assert len(Ls) == Ls[-1] - Ls[0] + 1
        assert (Ls[0], Ls[-1]) == (R + 7, 30 - R)
    else:
        print(f"  {R} | {R + 7} | {30 - R} | 0 (мир пуст)")

worlds = [len([1 for (L, r) in pairs if r == R]) for R in range(4, 12)]
print("слагаемые:", worlds, "сумма", sum(worlds))
assert worlds == [16, 14, 12, 10, 8, 6, 4, 2]
assert all(worlds[i] + worlds[-1 - i] == 18 for i in range(4))
assert 4 * 18 == sum(worlds) == len(pairs) == 72
assert max(R for _, R in pairs) == 11
# условие «от 4 до 30» для L выполнено само
assert all(11 <= L <= 26 for L, _ in pairs)

# ловушка 1: без «+ 1» в каждом мире R = 4..11
print("ловушка без + 1:", sum((30 - R) - (R + 7) for R in range(4, 12)))
# ловушка 2: забыть «не меньше 4» для R (L по-прежнему от 4 до 30)
print("ловушка R с 1:", len([1 for L in range(1, 41) for R in range(1, 41) if ok(L, R, lo_R=1)]))
