# Перебор «в лоб» к главе 10 учебника Т3: шестеро ребят в ряд для фотографии.
# Все 720 расстановок шестерых по местам 1–6, фильтр — условия задачи.
from itertools import permutations

GIRLS = ["Хуана", "Ирис", "Сара"]
BOYS = ["Пабло", "Лео", "Марко"]
KIDS = GIRLS + BOYS
OTHERS = ["Ирис", "Сара", "Лео", "Марко"]

every = list(permutations(KIDS))  # every[i][m] — кто стоит на месте m + 1


def place(r, name):
    return r.index(name) + 1


def between(r):
    a, b = sorted((place(r, "Хуана"), place(r, "Пабло")))
    return [r[m - 1] for m in range(a + 1, b)]


def left(r):          # Хуана стоит левее Пабло
    return place(r, "Хуана") < place(r, "Пабло")


def three(r):         # между Хуаной и Пабло стоят хотя бы трое ребят
    return len(between(r)) >= 3


def girl(r):          # между Хуаной и Пабло стоит хотя бы одна девочка
    return any(x in GIRLS for x in between(r))


CONDS = [("Хуана левее Пабло", left), ("между ними хотя бы трое", three),
         ("между ними хотя бы одна девочка", girl)]

print("всех расстановок без условий:", len(every))
good = [r for r in every if left(r) and three(r) and girl(r)]
print("ОТВЕТ N(расстановок) =", len(good))
no_girl = [r for r in every if left(r) and three(r)]
print("без условия про девочку:", len(no_girl), "-> тот же ответ:", len(no_girl) == len(good))
assert len(good) == len(no_girl) == 72

# таблица рамки: может ли условие нарушиться, когда два других выполнены
for i, (name, f) in enumerate(CONDS):
    others = [g for j, (_, g) in enumerate(CONDS) if j != i]
    bad = [r for r in every if all(g(r) for g in others) and not f(r)]
    print(f"«{name}» нарушено при двух других: {len(bad)} расстановок -> может нарушиться: {'да' if bad else 'нет'}")


def arr(d):
    r = [None] * 6
    for nm, m in d.items():
        r[m - 1] = nm
    rest = [k for k in KIDS if k not in d]
    for m in range(6):
        if r[m] is None:
            r[m] = rest.pop(0)
    return tuple(r)


ex1 = arr({"Пабло": 1, "Ирис": 2, "Хуана": 5})
ex2 = arr({"Хуана": 1, "Ирис": 2, "Пабло": 3})
print("пример строки 1 (Пабло 1, Ирис 2, Хуана 5):", ex1, "левее:", left(ex1), "трое:", three(ex1), "девочка:", girl(ex1))
print("пример строки 2 (Хуана 1, Ирис 2, Пабло 3):", ex2, "левее:", left(ex2), "трое:", three(ex2), "девочка:", girl(ex2))
assert not left(ex1) and three(ex1) and girl(ex1)
assert left(ex2) and not three(ex2) and girl(ex2)

# раздел 1: места для Хуаны и Пабло, группы по месту Хуаны
pairs = sorted({(place(r, "Хуана"), place(r, "Пабло")) for r in good})
groups = [[p for (h, p) in pairs if h == x] for x in range(1, 7)]
for x, g in enumerate(groups, 1):
    print(f"Хуана на месте {x}: места Пабло {g} -> {len(g)}")
print("N(мест для Хуаны и Пабло) =", len(pairs))
assert [len(g) for g in groups] == [2, 1, 0, 0, 0, 0] and len(pairs) == 3

# раздел 2: при каждой паре мест — сколько расстановок остальных четверых
per = {pr: sum(1 for r in good if (place(r, "Хуана"), place(r, "Пабло")) == pr) for pr in pairs}
print("N(расстановок четверых на свободные места) по парам:", per)
assert set(per.values()) == {24}
free15 = [m for m in range(1, 7) if m not in (1, 5)]
print("свободные места при Хуане 1 и Пабло 5:", free15)
print("сборка 3 * 24 =", 3 * 24)

# ловушки
trap1 = sum(1 for r in every if three(r) and girl(r))
print("ловушка 1, без «Хуана левее Пабло»:", trap1)
trap2 = sum(1 for r in good if len(between(r)) == 3)
print("ловушка 2, «ровно трое» вместо «хотя бы трое»:", trap2)
trap3 = sum(sum(1 for x in between(r) if x in GIRLS) for r in good)
formula3 = sum((p - h - 1) * 2 * 6 for (h, p) in pairs)
print("ловушка 3, одна девочка между ними + трое остальных как угодно:", trap3, "(по формуле", formula3, ")")
assert (trap1, trap2, trap3, formula3) == (144, 48, 120, 120)
print("все проверки пройдены")
