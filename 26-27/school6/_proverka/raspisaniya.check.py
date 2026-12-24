"""Проверка пары 8 «Теория расписаний»: числа учебника и ответы решебника против полного перебора.
Модель не знает правил глав: порядки, выборы и дележи перебираются все. Запуск: python3 raspisaniya.check.py
"""
import os
import re
from itertools import chain, combinations, permutations, product

HERE = os.path.dirname(os.path.abspath(__file__))
UCH = open(os.path.join(HERE, '..', 'math6_8_raspisaniya_uchebnik.md')).read()
RESH = open(os.path.join(HERE, '..', 'math6_8_raspisaniya_reshebnik.md')).read()
n = 0


def ok(cond, label):
    global n
    n += 1
    assert cond, 'НЕ СХОДИТСЯ: ' + label


def text(doc, *ss):
    for s in ss:
        ok(s in doc, f'нет в тексте: {s}')


# ---------- модели ----------
def project(jobs, hold=None):
    """Имитация по минутам: каждую минуту начинаем всё, что уже можно. jobs: имя → (длительность, предшественники)."""
    hold = hold or {}
    start, end, m = {}, {}, 0
    while len(end) < len(jobs):
        moved = True
        while moved:
            moved = False
            for j, (d, pre) in jobs.items():
                if j not in start and m >= hold.get(j, 0) and all(p in end and end[p] <= m for p in pre):
                    start[j] = m
                    moved = True
                if j in start and j not in end and m >= start[j] + d:
                    end[j] = m
                    moved = True
        m += 1
    return max(end.values()), start, end


def ends(order):
    m, out = 0, []
    for d in order:
        m += d
        out.append(m)
    return out


def late(order):
    """order: (длительность, срок); список опозданий."""
    return [max(0, e - s) for e, (_, s) in zip(ends([d for d, _ in order]), order)]


def flow(o1, o2=None):
    """Две машины; o1 — порядок на первой, o2 — на второй (номера работ внутри J)."""
    J, a, fin, m = o1[0], 0, {}, 0
    for i in o1[1]:
        a += J[i][0]
        fin[i] = a
    for i in (o2 or o1[1]):
        m = max(m, fin[i]) + J[i][1]
    return m


def best_flow(J):
    """Минимум по всем парам порядков на двух машинах и список лучших общих порядков."""
    P = list(permutations(range(len(J))))
    best = min(flow((J, p), q) for p in P for q in P)
    return best, [p for p in P if flow((J, p)) == best]


def best_events(I, gap=0, must=None):
    best, sets = 0, []
    for r in range(1, len(I) + 1):
        for c in combinations(sorted(I), r):
            if (must is None or must in c) and all(c[i][1] + gap <= c[i + 1][0] for i in range(r - 1)):
                if r > best:
                    best, sets = r, []
                sets.append(c)
    return best, sets


def greedy(I, key):
    out = []
    for x in sorted(I, key=key):
        if all(x[1] <= y[0] or y[1] <= x[0] for y in out):
            out.append(x)
    return sorted(out)


def split(L, k=2):
    return min(max(sum(x for x, w in zip(L, who) if w == m) for m in range(k)) for who in product(range(k), repeat=len(L)))


def big_first(L):
    b = [0, 0]
    for x in sorted(L, reverse=True):
        b[b[1] < b[0]] += x
    return max(b)


# ---------- УЧЕБНИК ----------
def pancakes(rest=15, tea=7):
    return {'замес': (5, []), 'отдых': (rest, ['замес']), 'блины': (12, ['отдых']), 'чистка': (8, []),
            'тушение': (14, ['чистка']), 'завернуть': (4, ['блины', 'тушение']), 'чай': (tea, [])}


T, S, E_ = project(pancakes())
ok(T == 36, 'гл.1 завтрак')
ok({k: (S[k], E_[k]) for k in S} == {'замес': (0, 5), 'отдых': (5, 20), 'блины': (20, 32), 'чистка': (0, 8), 'тушение': (8, 22),
                                     'завернуть': (32, 36), 'чай': (0, 7)}, 'гл.1 таблица')
for a, b in (('замесить тесто', 'замес'), ('тесто отдыхает', 'отдых'), ('испечь блины', 'блины'), ('почистить яблоки', 'чистка'),
             ('потушить яблоки', 'тушение'), ('завернуть', 'завернуть'), ('заварить чай', 'чай')):
    text(UCH, f'| {a} | {S[b]} | {E_[b]} |')
ok(sum(d for d, _ in pancakes().values()) == 65, 'гл.1 сумма')
ok(project(pancakes(tea=3))[0] == 36, 'гл.1 чай быстрее')
ok([project(pancakes(rest=r))[0] for r in (15, 5, 0)] == [36, 26, 26], 'гл.1 отдых теста')
one = {'замес': (0, 5), 'чистка': (5, 13), 'чай': (13, 20), 'блины': (20, 32), 'завернуть': (32, 36), 'отдых': (5, 20), 'тушение': (13, 27)}
ok(all(one[k][1] - one[k][0] == d and all(one[p][1] <= one[k][0] for p in pre) for k, (d, pre) in pancakes().items()), 'гл.1 один повар')
hands = sorted(one[k] for k in ('замес', 'чистка', 'чай', 'блины', 'завернуть'))
ok(all(x[1] == y[0] for x, y in zip(hands, hands[1:])), 'гл.1 один повар: руки')

# Изменяемый отдых в опыте и второй порядок одного повара.
for minutes in range(21):
    total, starts, ends_ = project(pancakes(rest=minutes))
    ok(ends_['блины'] == minutes+17 and starts['завернуть'] == max(22, minutes+17)
       and total == max(26, minutes+21), f'гл.1 опыт: {minutes}')
ok(project(pancakes(), {'чай': 5, 'чистка': 12})[0] == 38, 'гл.1 обмен чая и чистки')
text(UCH, '34 + 4 = 38', '8 + 7 = 15', 'критических путей два')

for p in permutations((1, 3, 10)):
    e = ends(p)
    text(UCH, f"| {', '.join(map(str, p))} | {', '.join(map(str, e))} | {sum(e)} |")
ok(min(permutations((1, 3, 10)), key=lambda p: sum(ends(p))) == (1, 3, 10), 'гл.2 лучший')
ok(sum(1 for _ in permutations(range(10))) == 3628800, 'гл.2 десять заказов')
for L in product(range(1, 6), repeat=4):          # правило «сначала короткие» на всех четвёрках
    if list(L) == sorted(L):
        ok(sum(ends(L)) == min(sum(ends(p)) for p in permutations(L)), f'гл.2 правило {L}')

# Ждём тост или жарим рыбу сразу. Ожидание тоста считаем от его заказа.
for order, target in (((10, 1), 20), ((1, 10), 13)):
    clock = total = 0
    for duration in order:
        arrival = int(duration == 1)
        clock = max(clock, arrival) + duration
        total += clock - arrival
    ok(total == target, f'гл.2 приход в разное время {order}')
text(UCH, '10 + 10 = 20', '1 + 12 = 13')
hat, cloak, dragon = (1, 10), (4, 5), (6, 8)
ok(late((hat, cloak, dragon)) == [0, 0, 3] and late((cloak, dragon, hat)) == [0, 2, 1], 'гл.3 таблицы')
ok(late((cloak, hat, dragon)) == [0, 0, 3], 'гл.3 обмен')
ok(min(max(late(p)) for p in permutations((hat, cloak, dragon))) == 2, 'гл.3 лучший')
scores = {p: (sum(ends([d for d, _ in p])), max(late(p))) for p in permutations((hat, cloak, dragon))}
ok(len(scores) == 6 and scores[hat, cloak, dragon] == (17, 3)
   and scores[cloak, hat, dragon] == (20, 3) and scores[cloak, dragon, hat] == (25, 2), 'гл.3 опыт, две цели')
ok(min(x for x, _ in scores.values()) == 17 and (17, 2) not in scores.values(), 'гл.3 нет общего лучшего порядка')
ok(min(max(late(p)) for p in permutations((cloak, dragon))) == 2, 'гл.3 оценка по двум срокам')
text(UCH, '1 + 5 + 11 = 17', '4 + 10 + 11 = 25', '10 − 8 = 2')
ok(max(late(((10, 10), (1, 2)))) == 9 and max(late(((1, 2), (10, 10)))) == 1, 'гл.3 запас')
for d in product((1, 2, 4), repeat=3):
    for s in product((2, 3, 5, 6), repeat=3):
        J = list(zip(d, s))
        ok(max(late(sorted(J, key=lambda j: j[1]))) == min(max(late(p)) for p in permutations(J)), f'гл.3 правило {J}')

F = [(10, 18), (11, 14), (13, 15), (14, 17), (16, 19), (17, 20)]
ok(best_events(F) == (3, [((11, 14), (14, 17), (17, 20))]), 'гл.4 лучшая программа')
ok([len(greedy(F, k)) for k in (lambda x: x[0], lambda x: x[1] - x[0], lambda x: x[1])] == [1, 2, 3], 'гл.4 три правила')
ok(sum(b - a for a, b in greedy(F[:-1], lambda x: x[1])) == 6 and len(greedy(F[:-1], lambda x: x[1])) == 2, 'гл.4 часы')
ok(best_events(F, must=F[2])[0] == 2 and sum(b-a for a,b in best_events(F)[1][0]) == 9, 'гл.4 опыт с Мухой')
allI = [(a, b) for a in range(5) for b in range(a + 1, 6)]
for c in combinations(allI, 4):
    optimum = best_events(c)[0]
    ok(len(greedy(c, lambda x: -x[0])) == optimum, f'гл.4 с конца {c}')
    ok(len(greedy(c, lambda x: x[1])) == optimum, f'гл.4 правило {c}')

ok(flow(([(10, 40), (40, 10)], (0, 1))) == 60 and flow(([(10, 40), (40, 10)], (1, 0))) == 90, 'гл.5 две партии')
W = [(70, 30), (90, 60), (20, 50), (40, 80)]
ok(best_flow(W) == (250, [(2, 3, 1, 0)]), 'гл.5 четыре партии')
ok(flow((W, (2, 0, 3, 1))) == 280, 'гл.5 по сумме')
for order in permutations(range(4)):
    elapsed = flow((W, order))
    ok(250 <= elapsed <= 350 and elapsed >= sum(d for w, d in W), f'гл.5 диапазон опыта {order}')
    ok(elapsed == min(flow((W, order), q) for q in permutations(order)), f'гл.5 общий порядок {order}')
ok(sum(w for w, d in W) == sum(d for w, d in W) == 220, 'гл.5 работа машин')
text(UCH, '20 + 50 = 70', '20 + 40 = 60', '70 + 80 = 150', '220 + 60 = 280')
P = [(100, 100), (10, 10), (10, 10)]
ok(best_flow(P)[0] == 220 == flow((P, (1, 0, 2))), 'гл.5 одеяло')


def johnson(J):
    left, right, rest = [], [], list(range(len(J)))
    while rest:
        m = min(min(J[i]) for i in rest)
        i = next(i for i in rest if m in J[i])
        rest.remove(i)
        left.append(i) if J[i][0] == m else right.insert(0, i)
    return left + right


for v in product((1, 2, 3, 5), repeat=6):
    J = list(zip(v[:3], v[3:]))
    ok(flow((J, johnson(J))) == best_flow(J)[0], f'гл.5 правило {J}')

ok(split((6, 5, 4, 3)) == big_first((6, 5, 4, 3)) == 9 and split((9, 3, 2, 1)) == 9, 'гл.6 банкет')
ok(split((3, 3, 2, 2, 2)) == 6 and big_first((3, 3, 2, 2, 2)) == 7, 'гл.6 ошибка правила')
ok(split((4, 4, 4)) == 8, 'гл.6 четвёрки')
ok(split((6, 6, 4, 4, 4)) == 12 and big_first((6, 6, 4, 4, 4)) == 14, 'гл.6 удвоение')
ok(split((24, 21, 16, 11, 8)) == 24 + 16 == 21 + 11 + 8 == 40, 'гл.6 проверка дележа')
text(UCH, '24 + 16 = 40', '21 + 11 + 8 = 40', '14 часов вместо 12')
ok({sum(c) for r in range(4) for c in combinations((4, 4, 4), r)} == {0, 4, 8, 12}, 'гл.6 разные суммы часов')
for L in combinations(list(range(1, 9)) * 2, 5):
    ok(6 * big_first(L) <= 7 * split(L), f'гл.6 одна шестая {L}')
for k, v in ((2, 2), (3, 4), (4, 8), (5, 16), (11, 1024)):
    ok(len({frozenset((frozenset(c), frozenset(range(k)) - frozenset(c))) for r in range(k + 1) for c in combinations(range(k), r)}) == v, 'гл.6 дележи')
ok(2 ** 4 == 16 and all(max(late((a, b))) == max(late((b, a))) for a in product((1, 3, 6), (4,)) for b in product((2, 5), (4,))), 'гл.3 равные сроки')
ok(2 ** 20 > 10 ** 6 and 2 ** 30 > 10 ** 9 and 2 ** 60 > 10 ** 18, 'гл.6 миллиарды')
ok(36 < 2 ** 60 / 10 ** 9 / (365.25 * 86400) < 37, 'гл.6 годы')

# ---------- РЕШЕБНИК ----------
ok(project({'баня': (30, []), 'мытьё': (20, ['баня']), 'чешуя': (25, ['мытьё']), 'гладить': (10, []),
            'завязать': (5, ['чешуя', 'гладить']), 'букет': (35, [])})[0] == 80, '1.1')
castle = {'пауки': (6, []), 'крыша': (9, ['пауки']), 'лестница': (4, []), 'цепи': (8, ['лестница']),
          'скрип': (6, ['крыша', 'цепи']), 'забор': (10, [])}
ok(project(castle)[0] == 21, '1.2 до')
quick = {j: project({**castle, j: (d - 5, p)})[0] for j, (d, p) in castle.items() if d > 5}
ok(quick == {'пауки': 18, 'крыша': 18, 'цепи': 21, 'скрип': 16, 'забор': 21}, '1.2')
circus = {'ковёр': (10, []), 'канат': (25, ['ковёр']), 'слон': (20, ['канат']), 'рисует': (15, []), 'клеит': (30, ['рисует'])}
ok(project(circus)[0] == 55 and 18 * 60 - 55 == 17 * 60 + 5 and project(circus, {'рисует': 15})[0] == 60, '1.3')

q = {p: sum(ends(p)) for p in permutations((7, 2, 12, 4))}
ok(min(q.values()) == 46 == q[(2, 4, 7, 12)] and q[(12, 7, 4, 2)] == 79 and list(q.values()).count(46) == 1, '2.1')
g = {p: sum(e * k for e, (_, k) in zip(ends([d for d, _ in p]), p)) for p in permutations(((3, 1), (6, 3), (8, 2)))}
ok(min(g.values()) == 61 == g[((6, 3), (3, 1), (8, 2))] and list(g.values()).count(61) == 1 and g[((3, 1), (6, 3), (8, 2))] == 64, '2.2')
for others in ((1, 2, 3, 4, 5, 6, 7, 8), (5, 5, 1, 9, 2, 2, 8, 3)):
    for k in range(9):
        a = others[:k] + (9, 4) + others[k:]
        b = others[:k] + (4, 9) + others[k:]
        ok(sum(ends(a)) - sum(ends(b)) == 5, '2.3 (1)')
    for k in range(7):
        a = others[:k] + (9,) + others[k:k + 2] + (4,) + others[k + 2:]
        b = others[:k] + (4,) + others[k:k + 2] + (9,) + others[k + 2:]
        ok(sum(ends(a)) - sum(ends(b)) == 15, '2.3 (2)')

K = ((3, 4), (4, 9), (5, 7), (2, 12))
ok(min(max(late(p)) for p in permutations(K)) == 3 and late(((3, 4), (5, 7), (4, 9), (2, 12))) == [0, 1, 3, 2], '3.1')
snow = {'ж': (4, 6, 11), 'в': (2, 1, 9), 'п': (3, 0, 10)}
arr = {p: [e + snow[c][1] - snow[c][2] for c, e in zip(p, ends([snow[c][0] for c in p]))] for p in permutations('жвп')}
ok([p for p, v in arr.items() if max(v) <= 0] == [('ж', 'в', 'п')] and arr[('в', 'п', 'ж')][2] == 4, '3.2')
Z = {'храп': (2, 3), 'икота': (4, 5), 'смех': (3, 10), 'чихание': (1, 8)}
ok(min(max(late(p)) for p in permutations(Z.values())) == 1, '3.3 (1)')
ok([z for z in Z if any(max(late(p)) == 0 for p in permutations([v for k, v in Z.items() if k != z]))] == ['храп', 'икота'], '3.3 (2)')


def times(num, stop):
    """События прямо из условия задачи решебника — «с 9 до 15»."""
    body = RESH.split(f'**{num}**')[1].split(stop)[0]
    return [(int(a), int(b)) for a, b in re.findall(r'с (\d+) до (\d+)', body)]


I = times('4.1', 'Он сидит')
r = best_events(I)
ok(len(I) == 8 and r[0] == 4 and set(r[1]) == {((10, 12), (13, 14), (14, 17), (17, 19)), ((11, 13), (13, 14), (14, 17), (17, 19))}, '4.1')
I = times('4.2', 'Каждый подвиг')
ok(len(I) == 8 and best_events(I, 1) == (4, [((9, 11), (12, 14), (15, 17), (18, 20))]) and best_events(I)[0] == 5, '4.2')
I = times('4.3', 'На каждом застолье')
r = best_events(I)
ok(len(I) == 9 and r[0] == 5 and ((8, 10), (10, 13), (13, 15), (15, 18), (18, 20)) in r[1], '4.3 (1)')
r = best_events(I, must=(12, 16))
ok(r[0] == 3 and ((8, 10), (12, 16), (18, 20)) in r[1], '4.3 (2)')

ok(sum(a for a, _ in [(8, 3), (5, 9), (4, 6), (6, 5)]) + 3 == 26, '5.3 слабая оценка')
for num, J, t_, order in (('5.1', [(8, 4), (5, 7), (6, 3), (2, 6)], 24, (3, 1, 0, 2)),
                          ('5.2', [(6, 3), (3, 7), (0, 4), (5, 0)], 14, (2, 1, 0, 3)),
                          ('5.3', [(8, 3), (5, 9), (4, 6), (6, 5)], 27, (2, 1, 3, 0))):
    b, orders = best_flow(J)
    ok(b == t_ and order in orders, num)
    if len(orders) > 1:
        print(num, 'другие лучшие порядки:', orders)

ok(split((9, 8, 7, 6, 4)) == 17 and big_first((9, 8, 7, 6, 4)) == 19, '6.1')
ok(split((5, 5, 5, 2, 1)) == 10, '6.2')
R = (10, 7, 5, 4, 3, 1)
ok([split(R, k) for k in (1, 2, 3, 4)] == [30, 15, 10, 10], '6.3')
halves = {frozenset((c, tuple(x for x in R if x not in c))) for r in range(7) for c in combinations(R, r) if sum(c) == 15}
ok(halves == {frozenset(((10, 5), (7, 4, 3, 1))), frozenset(((10, 4, 1), (7, 5, 3)))}, '6.3 два дележа')

text(RESH, '17:50', '17:20', '18:05', '15 − 10 = 5', '79 − 46 = 33',
     '4 + 6 = 10', '6 + 1 = 7', '9 + 6 = 15', '3 + 6 + 5 = 14', '17 − 9 = 8')
ok(17*60+5+45 == 17*60+50 and 17*60+20+45 == 18*60+5, '1.3 часы')
ok(q[12, 7, 4, 2] - q[2, 4, 7, 12] == 33, '2.1 направление сравнения')
ok([arr['ж', 'в', 'п'][i] + snow[c][2] for i,c in enumerate('жвп')] == [10, 7, 9], '3.2 доставка')
J = [(8, 3), (5, 9), (4, 6), (6, 5)]
ok(best_flow(J)[1] == [(2, 1, 3, 0), (2, 3, 1, 0)], '5.3 два лучших порядка')
ok(ends([J[i][0] for i in (2,3,1,0)]) == [4,10,15,23] and
   [flow((J, (2,3,1,0)[:n_])) for n_ in range(1,5)] == [10,15,24,27], '5.3 второй порядок')
print(f'сошлось проверок: {n}')
