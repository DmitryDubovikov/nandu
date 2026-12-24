"""Проверка пары 2b «Зависимости и функции»: формулы учебника и ответы решебника против прямого счёта по сюжету.
Каждая формула сверяется с моделью, которая о формуле не знает. Запуск: python3 zavisimosti.check.py
"""
from itertools import combinations
from math import ceil

n = 0


def ok(cond, label):
    global n
    n += 1
    assert cond, 'НЕ СХОДИТСЯ: ' + label


def same(f, model, xs, label):
    for x in xs:
        ok(f(x) == model(x), f'{label}, x = {x}: {f(x)} и {model(x)}')


def first(cond):
    x = 0
    while not cond(x):
        x += 1
    return x


divs = lambda k: sum(k % d == 0 for d in range(1, k + 1))

# ---------- УЧЕБНИК ----------
ok([[d for d in range(1, k + 1) if k % d == 0] for k in range(1, 7)]
   == [[1], [1, 2], [1, 3], [1, 2, 4], [1, 5], [1, 2, 3, 6]], 'гл.1 таблица делителей')
ok([divs(k) for k in range(1, 10)] == [1, 2, 2, 3, 2, 4, 2, 4, 3], 'гл.1 и 6 делители')
ok(3 * 5 + 4 == 19 and 3 * 7 + 4 == 25 and 3 * 1 + 4 == 7, 'гл.1 лодка')


def rope(cuts, layers=2):
    """Верёвка длиной layers, сложенная зигзагом; разрезы на разных расстояниях от сгиба."""
    pts = set()
    for c in range(1, cuts + 1):
        d = c / (cuts + 1)
        for L in range(layers):
            pts.add(L + d if L % 2 == 0 else L + 1 - d)
    return len(pts) + 1


same(lambda x: 2 * x + 1, rope, range(0, 40), 'гл.2 верёвка')
ok(2 * 18 + 1 == 37, 'гл.2 37 кусков')
same(lambda x: 2 * x - 1, lambda x: len({(0, i) for i in range(x)} | {(i, 0) for i in range(x)}), range(1, 30), 'гл.2 уголок')
ok(300 * 2 + 500 == 1100 and 300 * 5 + 500 == 2000, 'гл.2 мастер')
ok([x * x + 1 for x in range(1, 6)] == [2, 5, 10, 17, 26] and 10 * 10 + 1 == 101, 'гл.3 тюльпаны')
same(lambda x: x * (x + 1) // 2, lambda x: sum(range(1, x + 1)), range(1, 40), 'гл.3 кегли')
ok(20 * 21 // 2 == 210 and 2 ** 10 == 1024 and 2 ** 5 == 32, 'гл.3 числа')


def pizza(cuts):
    """Прямые общего положения: каждая новая добавляет (число пересечений + 1) кусков."""
    return 1 + sum(k + 1 for k in range(cuts))


ok([pizza(k) for k in range(4)] == [1, 2, 4, 7], 'гл.3 пицца')
days = ['ср', 'чт', 'пт', 'сб', 'вс', 'пн', 'вт']
d = 0
for _ in range(100):
    d = (d + 1) % 7
ok(days[d] == 'пт' and days[99 % 7] == 'чт', 'гл.4 100 дней')
same(lambda k: 7 * k + 4, lambda k: [x for x in range(400) if days[x % 7] == 'вс'][k], range(40), 'гл.4 воскресенья')
ok(str(2 ** 50)[-1] == '4' and str(2 ** 100)[-1] == '6', 'гл.4 последняя цифра')
ok(ceil(28 / 4) == 7 and ceil(30 / 4) == 8 and 30 // 4 == 7, 'гл.5 лодки, коробки')
seats = [(k, m) for k in range(1, 20) for m in range(1, 5)]
ok(seats[22] == (6, 3) and seats[23] == (6, 4) and seats[24] == (7, 1), 'гл.5 купе')
white = [k for k in range(1, 300) if k % 3]
ok(white[49] == 74 and white[50] == 76, 'гл.5 доски')


def climb(goal, up, down):
    h = day = 0
    while True:
        day += 1
        h += up
        if h >= goal:
            return day
        h -= down


ok(climb(10, 3, 2) == 8, 'гл.5 улитка')
ok([4 * x + 1 for x in range(1, 6)] == [5, 9, 13, 17, 21], 'гл.6 А')
ok([x * x + 2 for x in range(1, 6)] == [3, 6, 11, 18, 27], 'гл.6 Б')
ok([3 ** x for x in range(1, 6)] == [3, 9, 27, 81, 243], 'гл.6 В')
ok([ceil(x / 3) for x in range(1, 6)] == [1, 1, 1, 2, 2], 'гл.6 Д')
ok([x for x in range(1, 20) if x % 3 != 1][:5] == [2, 3, 5, 6, 8], 'гл.6 Е')


def chain(cells, sides):
    """Стенки ряда ячеек: у соседних одна общая."""
    return cells * sides - (cells - 1)


same(lambda x: 3 * x + 1, lambda x: chain(x, 4), range(1, 40), 'гл.6 спички')
ok(chain(20, 4) == 61, 'гл.6 61 спичка')
same(lambda x: x * (x - 3) // 2, lambda x: sum((b - a) % x not in (1, x - 1) for a, b in combinations(range(x), 2)),
     range(3, 20), 'гл.6 диагонали')
ok(12 * 9 // 2 == 54, 'гл.6 двенадцатиугольник')

# ---------- РЕШЕБНИК ----------
ok(6 * 6 + 5 == 41 and 6 * 10 + 5 == 65, '1.1')
ok(first(lambda s: s > 0 and sum(abs(v - s) == 1 for v in range(1, s + 2)) > 1) == 2, '1.2')
words = 'один два три четыре пять шесть семь восемь девять десять одиннадцать'.split()
L = [len(w) for w in words]
ok(L == [4, 3, 3, 6, 4, 5, 4, 6, 6, 6, 11] and [k + 1 for k, v in enumerate(L) if v == k + 1] == [3, 11], '1.3')
ok(5 * 2 + 2 == 12 and 5 * 5 + 2 == 27 and 5 * 16 + 2 == 82, '2.1')
ok((3 - 1) * 2 == 4 and (12 - 1) * 2 == 22, '2.2')
same(lambda x: 2 * x + 2, lambda x: 4 * x - 2 * (x - 1), range(1, 40), '2.3')
ok(2 * 24 + 2 == 50, '2.3 50 гномов')
ok([x * x + 3 for x in range(1, 6)] == [4, 7, 12, 19, 28] and 12 * 12 + 3 == 147, '3.1')
same(lambda x: x * (x - 1) // 2, lambda x: len(list(combinations(range(x), 2))), range(1, 20), '3.2')
ok(12 * 11 // 2 == 66, '3.2 двенадцать')
ok(2 ** 4 == 16 and 2 ** 7 == 128 and 2 ** 6 == 64, '3.3')
h = 9
for _ in range(80):
    h = h % 12 + 1
ok(h == 5, '4.1')
g = ['Ах', 'Бах', 'Вах', 'Гах', 'Дах']
ok(g[82 % 5] == 'Вах' and g[94 % 5] == 'Дах', '4.2')
ok(str(3 ** 75)[-1] == '7' and {str(3 ** k)[-1] for k in range(1, 200)} == set('3971'), '4.3')
ok(ceil(18 / 6) == 3 and ceil(50 / 6) == 9 and [x for x in range(1, 60) if ceil(x / 6) == 4] == list(range(19, 25)), '5.1')
th = [(r, m) for r in range(1, 20) for m in range(1, 10)]
ok(th[62] == (7, 9) and th[63] == (8, 1), '5.2')
doors = [k for k in range(1, 200) if k % 4]
ok(doors[29] == 39 and doors[39] == 53 and doors.index(99) + 1 == 75, '5.3')
same(lambda x: 4 * x + 4, lambda x: sum(not (0 < i <= x and 0 < j <= x) for i in range(x + 2) for j in range(x + 2)),
     range(1, 40), '6.1')
ok(4 * 24 + 4 == 100, '6.1 сто плиток')
wk = ['пт', 'сб', 'вс', 'пн', 'вт', 'ср', 'чт']
ok(wk[200 % 7] == 'вт', '6.2')
ok([x * (x + 1) for x in (1, 2, 3, 4, 9, 15)] == [2, 6, 12, 20, 90, 240], '6.3')
ok([ceil(m / 5) * 100 for m in (23, 25, 26, 40, 41)] == [500, 500, 600, 800, 900], '6.4')
ok(first(lambda b: 100 - b == 1) == 99, '6.5')
ok(first(lambda k: 3 ** k > 1000) == 7 and 3 ** 6 == 729 and 3 ** 7 == 2187, '6.6')
ok(climb(21, 5, 3) == 9, '6.7')
pieces = {1 + 3 * k for k in range(300)}
ok(100 in pieces and 200 not in pieces and 1 + 3 * 33 == 100, '6.8')

# Дополнительные случаи, вопросы со звездой и опыты.
ok(3 * 2 + 4 == 10 and 3 * 3 == 9 and 3 * 4 == 12 and 3 * 2 == 6, 'гл.1 вход и выход')
ok(2 * 1100 == 2200 and 4 * 300 + 500 == 1700 and 2200 - 1700 == 500, 'гл.2 два вызова и один')
for layers in (1, 2, 3):
    same(lambda x: layers * x + 1, lambda x: rope(x, layers), range(6), f'гл.2 слоёв {layers}')
ok([max(1, k) + max(1, 6 - k) for k in range(7)] == [7, 6, 6, 6, 6, 6, 7], 'гл.2 два бублика')
ok(23**2 - 22**2 == 45 and all((i+1)**2 - i**2 != 46 for i in range(100)), 'гл.3 уголки')
ok([i for i in range(1, 101) if all(days[j] == days[(j+i) % 7] for j in range(7))] ==
   list(range(7,101,7)), 'гл.4 периоды')
ok(days[10 % 7] == 'сб' and days[7 % 7] == 'ср' and days[6] == 'вт', 'гл.4 два календаря')
same(lambda x: ((x-1)//4 + 1, (x-1)%4 + 1), lambda x: seats[x-1], range(1, len(seats)+1), 'гл.5 места до нашего')
for descent in range(3):
    same(lambda h: 1 + ceil(max(0,h-3)/(3-descent)), lambda h: climb(h,3,descent), range(2,13), 'гл.5 последний день')
ok([sum(b-a not in (1, 6) for b in range(a+1, 8)) for a in range(1,8)] == [4,4,3,2,1,0,0], 'гл.6 семиугольник')
ok([len({2*x, x*x+1, 2**x, x+1}) for x in range(1,6)] == [1,3,4,4,4], 'гл.6 чёрный ящик')
ok(first(lambda x: x != min(x,100)) == 101, 'гл.6 зал на 100 мест')

print(f'сходится: {n} проверок')
