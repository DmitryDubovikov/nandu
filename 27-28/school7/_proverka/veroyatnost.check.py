"""Проверка пары 4 «Вероятность» (7 класс): каждый ответ — полным перебором равновозможных исходов (Fraction),
без формул сложения, умножения и дополнения. Каждое число сверяется ещё и с текстом MD.
Запуск: python3 27-28/school7/_proverka/veroyatnost.check.py
"""
import os
import random
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import lcm

HERE = os.path.dirname(os.path.abspath(__file__))
UCH = open(os.path.join(HERE, '..', 'math7_4_veroyatnost_uchebnik.md')).read()
RES = open(os.path.join(HERE, '..', 'math7_4_veroyatnost_reshebnik.md')).read()
OTV = RES.split('# Ответы')[1]
n = 0


def ok(cond, label):
    global n
    n += 1
    assert cond, 'НЕ СХОДИТСЯ: ' + label


def txt(src, *ss):
    for s in ss:
        ok(s in src, 'нет в тексте: ' + s)


def P(omega, ev, given=lambda w: True):
    """Доля подходящих среди равновозможных исходов, при которых выполнено given."""
    w = [x for x in omega if given(x)]
    return F(sum(1 for x in w if ev(x)), len(w))


def E(omega, val):
    omega = list(omega)
    return F(sum(F(val(x)) for x in omega), len(omega))


D = range(1, 7)
D2 = list(product(D, D))
coin = lambda k: list(product('ОР', repeat=k))

# ================= УЧЕБНИК =================
# глава 1
ok(P(coin(2), lambda w: w[0] != w[1]) == F(1, 2) and P(coin(2), lambda w: w == ('О', 'О')) == F(1, 4), '1 две монеты')
sums = {s: P(D2, lambda w: sum(w) == s) for s in range(2, 13)}
ok(sums[2] == F(1, 36) and sums[7] == F(1, 6) and all(sums[7] > sums[s] for s in sums if s != 7), '1 сумма 7')
ok(sums[7] / sums[2] == 6 and len(sums) == 11, '1 в шесть раз')
for r in D:                                         # таблица сумм в MD
    txt(UCH, f'| {r} | ' + ' | '.join(str(r + c) for c in D) + ' |')
socks = list(combinations('БББЧЧЧЧ', 2))
ok(len(socks) == 21 and P(socks, lambda w: w[0] == w[1]) == F(3, 7), '1 носки')
ok(P(coin(2), lambda w: 'О' in w) == F(3, 4), '1 Д’Аламбер')
un = {tuple(sorted(w)) for w in D2}
ok(len(un) == 21 and sum(sum(w) == 7 for w in un) == 3, '1 ошибка: 3/21')
# глава 2
ok(P(D2, lambda w: 6 in w) == F(11, 36), '2 два броска')
ok(P(D2, lambda w: sum(w) in (7, 11)) == F(2, 9), '2 7 или 11')
D3 = list(product(D, repeat=3))
ok(len(D3) == 216 and P(D3, lambda w: 6 in w) == F(91, 216), '2 три броска')
week = list(product(range(7), repeat=5))
ok(len(week) == 16807 and sum(len(set(w)) == 5 for w in week) == 2520, '2 дни недели, счёт')
ok(P(week, lambda w: len(set(w)) < 5) == F(2041, 2401) and round(2041 / 2401, 2) == 0.85, '2 дни недели')
dist = {0: F(1)}                                    # 23 человека: идём по людям, храним число занятых дней
for _ in range(23):
    new = {}
    for k, p in dist.items():
        new[k] = new.get(k, 0) + p * F(k, 365)
        new[k + 1] = new.get(k + 1, 0) + p * F(365 - k, 365)
    dist = new
ok(sum(dist.values()) == 1 and F(1, 2) < 1 - dist[23] < F(52, 100), '2 дни рождения, 23')
ok(any(6 not in w for w in product(D, repeat=6)), '2 шесть бросков без шестёрки')
# глава 3
candy = list(permutations([('в', 1), ('в', 2), ('в', 3), ('м', 1), ('м', 2)], 2))
ok(len(candy) == 20 and P(candy, lambda w: w[0][0] == w[1][0] == 'в') == F(3, 10), '3 обе вишнёвые')
ok(P(candy, lambda w: w[0][0] != w[1][0]) == F(3, 5), '3 разные')
ok(P(product('вввмм', repeat=2), lambda w: w == ('в', 'в')) == F(9, 25), '3 с возвращением')
lots = list(permutations(range(5)))
for k in range(5):
    ok(P(lots, lambda w: w[k] == 0) == F(1, 5), f'3 жребий, место {k + 1}')
back = list(product(range(5), repeat=2))
ok(P(back, lambda w: w[0] == 0) == F(1, 5) and P(back, lambda w: w[0] != 0 and w[1] == 0) == F(4, 25), '3 жребий с возвращением')


def spread(tree, start=F(1)):
    """Идём по развилкам, деля поток поровну; tree — вложенные списки, листья — метки. → {метка: доля}"""
    if not isinstance(tree, list):
        return {tree: start}
    out = {}
    for b in tree:
        for k, v in spread(b, start / len(tree)).items():
            out[k] = out.get(k, 0) + v
    return out


ok(spread([['с', '-', '-'], ['с', '-']])['с'] == F(5, 12), '3 мышь')
mice = [m for m in product(range(2), range(6))]     # 12 равновозможных: сторона × (номер из 6 → коридор)
ok(P(mice, lambda m: m[1] % (3 if m[0] == 0 else 2) == 0) == F(5, 12), '3 мышь, 12 исходов')
# глава 4
pr = {2: 10, 1: 2, 0: 0}
ok(E(coin(2), lambda w: pr[w.count('О')]) == F(7, 2), '4 две монеты')
ok(E(D2, lambda w: 5 if sum(w) == 7 else -1) == 0, '4 спор о семёрке')
ok(E(range(1000), lambda i: 500 if i == 0 else 0) == F(1, 2), '4 лотерея')
# глава 5: условная вероятность. Неравные шансы — колесо из 120 (или 12) равных мелких секторов
ok(P(D, lambda x: x == 6, lambda x: x % 2 == 0) == F(1, 3), '5 чётное')
crowd = lambda a, b, c_, d: [(1, 1)] * a + [(1, 0)] * b + [(0, 1)] * c_ + [(0, 0)] * d       # (признак строки, признак столбца)
dr = crowd(6, 2, 4, 8)
ok(len(dr) == 20 and P(dr, lambda w: w[1], lambda w: w[0]) == F(3, 4) and P(dr, lambda w: w[0], lambda w: w[1]) == F(3, 5), '5 драконы')
ok(P(dr, lambda w: w[1], lambda w: not w[0]) == F(1, 3) and P(dr, lambda w: not w[1], lambda w: w[0]) == F(1, 4), '5 ошибка 3')
eda = 'к' * 48 + 'с' * 36 + 'п' * 24 + 'т' * 12
ok([P(eda, lambda w: w == x, lambda w: w != 'к') for x in 'спт'] == [F(1, 2), F(1, 3), F(1, 6)], '5 столовая')
ok(P(eda, lambda w: w != 'т', lambda w: w != 'к') == F(5, 6), '5 не торт')
yard = list(product(range(8), repeat=2))            # двор 8 × 8; сад — угол 4 × 4; куст — половина сада
ok(P(yard, lambda w: w[0] < 4 and w[1] < 2) == F(1, 8) and P(yard, lambda w: w[0] < 4 and w[1] < 4) == F(1, 4)
   and P(yard, lambda w: w[0] < 4 and w[1] < 2, lambda w: w[0] < 4 and w[1] < 4) == F(1, 2), '5 кот')
sweets = list(permutations('ввввмм'[1:], 2))
ok(P(sweets, lambda w: w == ('в', 'в')) == F(3, 10) and P(sweets, lambda w: w[1] == 'в', lambda w: w[0] == 'в') == F(2, 4), '5 конфеты')
ok([P(D, lambda x: x % 2 == 0, lambda x: x > k) for k in (1, 2, 3)] == [F(3, 5), F(1, 2), F(2, 3)], '5 новости')
txt(UCH, '| разделили на 6/10 | 0 | 1/2 | 1/3 | 1/6 | 1 |', '| больше 1 | 2, 3, 4, 5, 6 | 3/5 |', '| больше 3 | 4, 5, 6 | 2/3 |')
# глава 6
fam = list(product('МД', repeat=2))
ok(P(fam, lambda w: w == ('М', 'М'), lambda w: w[0] == 'М') == F(1, 2), '6 старший')
ok(P(fam, lambda w: w == ('М', 'М'), lambda w: 'М' in w) == F(1, 3), '6 хотя бы один')
fc = list(product(fam, (0, 1)))
ok(len(fc) == 8 and P(fc, lambda w: w[0] == ('М', 'М'), lambda w: w[0][w[1]] == 'М') == F(1, 2), '6 выбран ребёнок')


def monty(N, change, knows=True):
    """N коробок, твоя — 0. Ведущий открывает N − 2 чужих. Равновозможные исходы с весами-повторами.
    knows: открывает только пустые; иначе — любые, берём лишь случаи, где приза не видно."""
    win = tot = 0
    L = lcm(1, N - 1)
    for prize in range(N):
        opts = [o for o in combinations(range(1, N), N - 2) if not knows or prize not in o]
        for o in opts:
            w = L // len(opts)
            if prize in o:
                continue
            tot += w
            rest = next(b for b in range(1, N) if b not in o)
            win += w * ((rest if change else 0) == prize)
    return F(win, tot)


ok(monty(3, True) == F(2, 3) and monty(3, False) == F(1, 3), '6 Монти Холл')
ok(monty(100, True) == F(99, 100), '6 сто коробок')
ok(monty(3, True, False) == F(1, 2), '6 забывчивый ведущий')
# при знающем ведущем ответ тот же и тогда, когда известно, какую именно он открыл
W = [(p, o) for p in (1, 2, 3) for o in ((2, 3) if p == 1 else (3, 3) if p == 2 else (2, 2))]
for o in (2, 3):
    ok(P(W, lambda w: w[0] != 1, lambda w: w[1] == o) == F(2, 3), f'6 открыта именно {o}')
# та же игра с монетой ведущего: исход = место приза × монета, как в таблице учебника
opened = lambda w: next(b for b in ((2, 3) if w[1] == 'О' else (3, 2)) if b != w[0])
G = list(product((1, 2, 3), 'ОР'))
ok([opened(w) for w in G] == [2, 3, 3, 3, 2, 2], '6 таблица с монетой')
txt(UCH, '| ведущий открыл | 2 | 3 | 3 | 3 | 2 | 2 |')
for o in (2, 3):
    ok(P(G, lambda w: w[0] != 1, lambda w: opened(w) == o) == F(2, 3), f'6 по правилу, открыта {o}')
# глава 7: улика. Деревня гномов — перебор поимённо
def village(sick, well, ring_s, ring_w):
    """(больных, здоровых) → доля больных среди тех, у кого звенело; каждый гном — отдельный исход."""
    people = [(1, i < sick * ring_s) for i in range(sick)] + [(0, i < well * ring_w) for i in range(well)]
    return P(people, lambda w: w[0] == 1, lambda w: w[1])


T9, T1 = F(9, 10), F(1, 10)
ok(village(10, 90, T9, T1) == F(1, 2), '7 чихомер')
ok(village(10, 990, T9, T1) == F(1, 12), '7 редкая')
ok(village(100, 900, F(3, 10), F(3, 10)) == F(1, 10), '7 бесполезный')
two = [(z, x, y) for z in (1,) * 1 + (0,) * 9 for x in range(10) for y in range(10)]     # больной/здоровый × прибор 1 × прибор 2
rings = lambda z, x: x < (9 if z else 1)
ok(len(two) == 1000 and [sum(1 for w in two if w[0] == z and rings(z, w[1]) and rings(z, w[2])) for z in (1, 0)] == [81, 9], '7 оба')
ok([sum(1 for w in two if w[0] == z and rings(z, w[1])) for z in (1, 0)] == [90, 90], '7 первый')
ok(P(two, lambda w: w[0] == 1, lambda w: rings(w[0], w[1]) and rings(w[0], w[2])) == T9, '7 два звонка')
txt(UCH, '| звенит первый прибор | 90 | 90 | 1/2 |', '| звенят оба | 81 | 9 | 9/10 |', '9/108 = 1/12')
# глава 8
ok(P(coin(6), lambda w: set(w) == {'О'}) == F(1, 64), '7 шесть орлов')
ok(P(coin(6), lambda w: w[5] == 'О', lambda w: set(w[:5]) == {'О'}) == F(1, 2), '7 шестой бросок')
r = random.Random(4)
h, rec = 0, {}
for i in range(1, 10001):
    h += r.random() < 0.5
    if i in (10, 100, 1000, 10000):
        rec[i] = h
ok(list(rec.values()) == [7, 54, 492, 5051], '7 запись программы')
ok([abs(2 * v - k) for k, v in rec.items()] == [4, 8, 16, 102], '7 разница')
runs = []
for seed in range(1, 13):
    q, c, line = random.Random(seed), 0, []
    for i in range(1, 10001):
        c += q.random() < 0.5
        if i in (10, 100, 1000, 10000):
            line.append((c, abs(2 * c - i)))
    runs.append(line)
ok(sum(all(a[1] < b[1] for a, b in zip(w, w[1:])) for w in runs) == 5, '7 разница росла в 5 записях из 12')
ok((min(w[3][0] for w in runs), max(w[3][0] for w in runs)) == (4978, 5071), '7 доля в 12 записях')
txt(UCH, 'в 5 записях из 12', 'от 0,4978 до 0,5071')
txt(UCH, '| орлов | 7 | 54 | 492 | 5051 |', '| 4 | 8 | 16 | 102 |', '| 0,7 | 0,54 | 0,492 | 0,5051 |')
ok(round(510 / 1010, 3) == 0.505, '7 растворились')
for k, c, p in ((2, 2, F(1, 2)), (4, 6, F(3, 8)), (6, 20, F(5, 16))):
    ok(sum(w.count('О') * 2 == k for w in coin(k)) == c and F(c, 2 ** k) == p, f'7 ровно половина, {k}')


def heads(k):
    """Число цепочек длины k с данным числом орлов — шаг за шагом, без сочетаний."""
    c = [1]
    for _ in range(k):
        c = [a + b for a, b in zip(c + [0], [0] + c)]
    return c


def between(k, lo, hi):
    return F(sum(v for j, v in enumerate(heads(k)) if lo * k <= j <= hi * k), 2 ** k)


ok(heads(6) == [sum(w.count('О') == j for w in coin(6)) for j in range(7)], '7 счёт цепочек против перебора')
lo, hi = F(2, 5), F(3, 5)
ok(round(float(between(10, lo, hi)), 3) == 0.656 and round(float(between(100, lo, hi)), 3) == 0.965, '7 близко: 10, 100')
ok(between(1000, lo, hi) > F(999999, 1000000), '7 близко: 1000')
half = [between(k, F(1, 2), F(1, 2)) for k in range(2, 101, 2)]
ok(round(float(half[4]), 3) == 0.246 and round(float(half[-1]), 2) == 0.08 and all(a > b for a, b in zip(half, half[1:])), '7 ровно половина дальше')
ok(round(float(between(10, F(7, 10), 1)), 2) == 0.17, '7 семь или больше из десяти')

# Интерактивные опыты и вопросы со звёздочкой. Проверяем на точных долях.
events = [set(s) for size in range(7) for s in combinations(D, size)]
ok(len(events) == 64 and len({F(len(s), 6) for s in events}) == 7, 'введение: события и вероятности')
A, B = {2, 4, 6}, {4, 5, 6}
ok((A | B, A & B, set(D) - A, A - B) == ({2, 4, 5, 6}, {4, 6}, {1, 3, 5}, {2}), 'круги')
ok(P(D, A.__contains__, B.__contains__) == P(D, B.__contains__, A.__contains__) == F(2, 3), 'пересечение и условие')
loaded = [1, 2, 3, 4, 5] + [6] * 5
ok(P(loaded, A.__contains__) == F(7, 10) and P(loaded, lambda x: x == 6) == F(1, 2), 'нечестный кубик')
ok([sum(w.index(6) == i for w in D3 if 6 in w) for i in range(3)] == [36, 30, 25], 'первая шестёрка')
ok(round(100 * float(1 - dist[23]), 1) == 50.7, '23 человека')
distinct22 = F(1)
for i in range(22):
    distinct22 *= F(365 - i, 365)
ok(round(100 * float(1 - distinct22), 1) == 47.6 and distinct22 > F(1, 2) > dist[23], 'порог совпадения')
ok(len(list(combinations(range(23), 2))) == 253, 'пары дат')
ok(P(product('вввмм', repeat=2), lambda w: w[0] != w[1]) == F(12, 25), 'разные конфеты с возвращением')
ok(P(['ОО', 'РР'], lambda x: x == 'ОО') == F(1, 2), 'повтор одной записи')
ok([p for p in range(25) if E([p, 2, 2, 0], lambda x: x - 4) == 0] == [12], 'честный приз')
ok([E(coin(1), lambda w: bet if w[0] == 'О' else -bet) for bet in [1, 100]] == [0, 0], 'две ставки')
ok(P([1, 2, 3], lambda p: p != 1, lambda p: p in (1, 2)) == F(1, 2), 'открывает 3 при возможности')
ok(village(10, 90, 0, 1) == 0 and village(10, 90, 1, 0) == 1, 'прибор с перевёрнутыми показаниями')
ok([sum(all(t == 'О' for t in w[:k]) for w in coin(6)) for k in range(6)] == [64, 32, 16, 8, 4, 2], 'пять подсказок')
ok(all(abs(F(v, m) - F(1, 2)) == F(abs(2 * v - m), 2 * m) for m, v in rec.items()), 'отклонение доли')
txt(UCH, '2 · 2 · 2 · 2 · 2 · 2 = 64', '47,6 %', '50,7 %', '23 · 22 : 2 = 253', '16 − 2 − 2 = 12', '51/10000 = 0,0051')

# ================= РЕШЕБНИК =================
t4 = list(product(range(1, 5), repeat=2))
s4 = {s: P(t4, lambda w: sum(w) == s) for s in range(2, 9)}
ok(max(s4, key=s4.get) == 5 and list(s4.values()).count(s4[5]) == 1 and s4[5] == F(1, 4) and s4[8] == F(1, 16), '1.1')
ok(P(coin(3), lambda w: w.count('О') == 2) == F(3, 8), '1.2')
near = lambda k: P(permutations(range(k)), lambda w: abs(w.index(0) - w.index(1)) == 1)
seats = list(combinations(range(5), 2))
ok(len(seats) == 10 and sum(b - a == 1 for a, b in seats) == 4, '1.3 пары мест')
ok(near(5) == F(2, 5) and [k for k in range(2, 9) if near(k) == F(1, 2)] == [4], '1.3')
owl = lambda k: P(coin(k), lambda w: 'О' in w)
ok(owl(4) == F(15, 16) and next(k for k in range(1, 12) if owl(k) > F(99, 100)) == 7 and owl(6) == F(63, 64), '2.1')
ok(P(range(1, 31), lambda x: x % 3 == 0 or x % 5 == 0) == F(7, 15), '2.2')
lift = list(product(range(6), repeat=4))
ok(P(lift, lambda w: len(set(w)) < 4) == F(13, 18) and P(lift, lambda w: len(set(w)) == 1) == F(1, 216), '2.3')
jar = list(permutations([('о', i) for i in range(6)] + [('п', i) for i in range(4)], 2))
ok(P(jar, lambda w: w[0][0] == w[1][0] == 'о') == F(1, 3) and P(jar, lambda w: w[0][0] != w[1][0]) == F(8, 15), '3.1')
ok(P(product('ккт', repeat=3), lambda w: w.count('т') == 1) == F(4, 9), '3.2')
cat = {}
for f in range(3):
    for b in range(5):
        if 0 < f + b < 6:
            cat[f, b] = spread([['р'] * f + ['-'] * b, ['р'] * (2 - f) + ['-'] * (4 - b)]).get('р', F(0))
ok(cat[1, 1] == F(3, 8), '3.3 (1)')
best = max(cat.values())
ok(best == F(3, 5) and {k for k, v in cat.items() if v == best} == {(1, 0), (1, 4)}, '3.3 (2)')
ok(cat[2, 0] == F(1, 2) and all(v <= F(1, 2) for (f, b), v in cat.items() if 0 < b < 4 and f == 1)
   and all(v <= F(1, 2) for (f, b), v in cat.items() if f != 1), '3.3 довод')
oct_ = [20, 4, 4, 4, 0, 0, 0, 0]
ok(E(oct_, lambda x: x) == 4 and E(oct_, lambda x: x - 5) == -1, '4.1')
hare = lambda pay: E(coin(3), lambda w: pay if len(set(w)) == 1 else -1)
ok(hare(4) == F(1, 4) and [p for p in range(1, 20) if hare(p) == 0] == [3], '4.2')
strat = {S: E(D2, lambda w: w[1] if w[0] in S else w[0]) for k in range(7) for S in combinations(D, k)}
top = max(strat.values())
ok(top == F(17, 4) and [S for S, v in strat.items() if v == top] == [(1, 2, 3)], '4.3')
pir = crowd(8, 2, 4, 16)
ok(len(pir) == 30 and P(pir, lambda w: w[1], lambda w: w[0]) == F(4, 5) and P(pir, lambda w: w[0], lambda w: w[1]) == F(2, 3), '5.1')
zv = 'жжжжжккккссм'
ok(F(zv.count('к'), 12) == F(1, 3) and F(zv.count('с'), 12) == F(1, 6) and P(zv, lambda w: w == 'м', lambda w: w != 'ж') == F(1, 7), '5.2')
ok(P(zv, lambda w: w == 'м', lambda w: w in 'см') == F(1, 3), '5.2 крылья')
red = lambda k, S_: P(D2, lambda w: w[0] == k, lambda w: sum(w) == S_)
ok(red(3, 7) == F(1, 6) and red(3, 6) == F(1, 5), '5.3 (1)')
ok(all(red(k, 7) == F(1, 6) for k in D) and [red(k, 6) for k in D] == [F(1, 5)] * 5 + [0], '5.3 (2)')
txt(OTV, '8/10 = 4/5', '8/12 = 2/3', '1/12 : 7/12 = 1/7', '1/12 : 3/12 = 1/3')
ok(P(D2, lambda w: w[0] == w[1], lambda w: sum(w) > 9) == F(1, 3) and P(D2, lambda w: 6 in w, lambda w: sum(w) > 9) == F(5, 6), '6.1')
pan = [(b, s) for b in ('пп', 'пх', 'хх') for s in (0, 1)]
ok(P(pan, lambda w: w[0][1 - w[1]] == 'п', lambda w: w[0][w[1]] == 'п') == F(2, 3), '6.2')
ok(monty(5, False) == F(1, 5) and monty(5, True) == F(4, 5) and monty(5, True, False) == F(1, 2), '6.3')
vas = list(product(range(5), range(1, 5)))          # место кролика × неподнятая чужая шляпа
seen = [w for w in vas if w[0] in (0, w[1])]
ok(len(vas) == 20 and len(seen) == 8 and sum(w[0] == 0 for w in seen) == 4, '6.3 счёт исходов')
ok(village(40, 160, F(3, 4), F(1, 8)) == F(3, 5) and village(40, 160, F(1, 4), F(7, 8)) == F(1, 15), '7.1')
ok(village(5, 995, 1, F(1, 5)) == F(5, 204) < F(1, 40), '7.2')


def coins(k):
    """4 монеты × все цепочки сторон: двухорловая первая."""
    W = [(m, w) for m in range(4) for w in product((0, 1), repeat=k)]
    return P(W, lambda w: w[0] == 0, lambda w: w[0] == 0 or all(w[1]))


ok([coins(k) for k in range(6)] == [F(1, 4), F(2, 5), F(4, 7), F(8, 11), F(16, 19), F(32, 35)], '7.3 ряд')
ok(coins(4) < F(9, 10) < coins(5), '7.3 пять орлов')
txt(OTV, '30/50 = 3/5', '10/150 = 1/15', '`5/204`', '4/(4 + 3) = 4/7', '| 1/4 | 2/5 | 4/7 | 8/11 | 16/19 | 32/35 |')
ok(F(248, 400) == F(62, 100) and F(62, 100) * 1000 == 620, '8.1')
ok(F(20 + 200, 420) == F(11, 21) and round(11 / 21, 2) == 0.52, '8.2')
ok(round(float(between(10, hi, 1)), 2) == 0.38 and between(1000, hi, 1) < F(1, 10 ** 6), '8.3 (1)')
ok(round(float(between(10, lo, 1)), 2) == 0.83 and between(1000, lo, 1) > 1 - F(1, 10 ** 6), '8.3 (2)')
ok(P(product(D, repeat=4), lambda w: 6 in w) == F(671, 1296) > F(1, 2), '9.1')
Z, K, S = (2, 4, 9), (1, 6, 8), (3, 5, 7)
beat = lambda a, b: P(product(a, b), lambda w: w[0] > w[1])
ok(beat(Z, K) == beat(K, S) == beat(S, Z) == F(5, 9), '9.2')
cap = list(product('ввн', repeat=2))
ok(P(cap, lambda w: w == ('в', 'н')) == P(cap, lambda w: w == ('н', 'в')) == F(2, 9), '9.3')


def cheese(order):
    """Партия — волчок из 3 равных секторов; у Котёнка 2 победных, у Медведя 1."""
    need = {'К': 2, 'М': 1}
    win = lambda w: [w[i] < need[order[i]] for i in range(3)]
    return P(product(range(3), repeat=3), lambda w: (lambda a: a[1] and (a[0] or a[2]))(win(w)))


ok(cheese('КМК') == F(8, 27) and cheese('МКМ') == F(10, 27), '9.4')

# ответы, напечатанные в решебнике, — те же, что посчитаны выше
txt(OTV, '4/16 = 1/4', '`1/16`', '`3/8`', '4/10 = 2/5', '`15/16`', '`7` сов', '`7/15`', '`13/18`', '1/216', '= 1/3`',
    '= 8/15`', '`4/9`', '= 3/8`', '= 3/5`', '`1` ракушку', '`1/4` морковки', '`3` морковки', '`4,25` пряника', '2/6 = 1/3',
    '`5/6`', '**6.2** `2/3`', '`1/5`', '`4/5`', '2) `1/2`', '`620`', '11/21', '671/1296', '`5/9`', '= 2/9`', '= 10/27`', '= 8/27`')
print('сошлось проверок:', n)
