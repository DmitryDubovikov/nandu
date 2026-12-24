"""Проверка пары «Справедливый делёж и голосование»: учебник и решебник против прямого разыгрывания правил.
Модели не знают формул текста: разрезы ищутся перебором позиций ножа, места и бюллетени пересчитываются с нуля,
обещания («не меньше доли», «касса не в минусе») проверяются по всем маленьким оценкам, ставкам и бюллетеням.
Таблицы оценок и бюллетеней берутся прямо из MD. Запуск: python3 delezh.check.py
"""
import os, re
from fractions import Fraction as F
from itertools import permutations, product, combinations_with_replacement
from math import lcm

HERE = os.path.dirname(os.path.abspath(__file__))
U = open(os.path.join(HERE, '..', 'math7_5_delezh_uchebnik.md')).read()
R = open(os.path.join(HERE, '..', 'math7_5_delezh_reshebnik.md')).read()
n = 0


def ok(cond, label):
    global n
    n += 1
    assert cond, 'НЕ СХОДИТСЯ: ' + label


def rowof(text, name, start, k):
    """k чисел из первой после start строки таблицы «| name | …»."""
    i = text.index(start)
    line = next(l for l in text[i:].split('\n') if re.match(r'\|\s*' + re.escape(name) + r'\s*\|', l))
    return [int(x) for x in re.findall(r'\d+', line.split('|', 2)[2])][:k]


# ---------- торт: нож ходит по мелкой сетке ----------
def val(v, x, y):
    """Цена куска от x до y (в ломтиках): считаем пересечение с каждым ломтиком."""
    return sum((v[i] * max(F(0), min(F(y), i + 1) - max(F(x), i)) for i in range(len(v))), F(0))


def knife(v, x, y, part):
    """Все положения ножа на сетке, при которых слева ровно part от куска [x, y]."""
    goal = val(v, x, y) * part
    g = lcm(*[a for a in v if a]) * goal.denominator * F(x).denominator
    hits = [F(k, g) for k in range(int(x * g), int(y * g) + 1) if val(v, x, F(k, g)) == goal]
    assert hits, 'нож не попал на сетку'
    return hits[0]


def divide(cutter, chooser, x, y):
    """«Дели и выбирай» → разрез, кусок режущего, кусок выбирающего (при равенстве — левый)."""
    c = knife(cutter, x, y, F(1, 2))
    a, b = (x, c), (c, y)
    if val(chooser, *a) >= val(chooser, *b):
        return c, b, a
    return c, a, b


def last_dim(vals, order):
    """Последний уменьшающий → {имя: кусок}, журнал обрезков."""
    N, x, rest, out, log = len(next(iter(vals.values()))), F(0), list(order), {}, []
    while len(rest) > 2:
        k = len(rest)
        end = holder = None
        for p in rest:
            v = vals[p]
            third = val(v, x, N) / k
            if end is None or val(v, x, end) > third:
                end, holder = knife(v, x, N, F(1, k)), p
                log.append((p, end))
        out[holder] = (x, end)
        x = end
        rest.remove(holder)
    p, q = rest
    _, out[p], out[q] = divide(vals[p], vals[q], x, F(N))
    return out, log


# учебник, гл. 1
L, B = rowof(U, 'Лиса', 'Разбор А. Лиса', 6), rowof(U, 'Барсук', 'Разбор А. Лиса', 6)
ok(sum(L) == sum(B) == 12, 'гл.1 суммы')
ok(val(L, 0, 3) == 3 and val(L, 3, 6) == 9, 'гл.1 посередине')
c, me, he = divide(B, L, F(0), F(6))
ok((c, val(B, *me), val(L, *he), he) == (3, 6, 9, (3, 6)), 'гл.1 режет Барсук')
c, me, he = divide(L, B, F(0), F(6))
ok((c, val(L, *me), val(B, *he), val(B, *me), he) == (4, 6, 8, 4, (0, 4)), 'гл.1 режет Лиса')
ok(knife([3, 5, 2, 2], F(0), F(4), F(1, 2)) == 1 + F(3, 5), 'гл.1 Енот')
for v in product(range(0, 4), repeat=4):
    if sum(v):
        for cut in range(5):
            ok(2 * max(sum(v[:cut]), sum(v[cut:])) >= sum(v), 'гл.1 выбирающему всегда не меньше половины')

# гл. 2
P = {k: rowof(U, k, 'Первая попытка', 9) for k in ('Ёж', 'Заяц', 'Крот')}
ok(all(sum(v) == 18 for v in P.values()), 'гл.2 суммы')
T = {k: [val(v, a, a + 3) for a in (0, 3, 6)] for k, v in P.items()}
ok(T == {'Ёж': [6, 6, 6], 'Крот': [9, 6, 3], 'Заяц': [9, 5, 4]}, 'гл.2 три части')
out, log = last_dim(P, ['Ёж', 'Заяц', 'Крот'])
ok(out == {'Заяц': (0, 2), 'Крот': (2, 5), 'Ёж': (5, 9)}, 'гл.2 куски')
ok(log == [('Ёж', 3), ('Заяц', 2)], 'гл.2 обрезки')
M = {a: [val(P[a], *out[b]) for b in ('Заяц', 'Крот', 'Ёж')] for a in P}
ok(M == {'Заяц': [6, 7, 5], 'Крот': [5, 9, 4], 'Ёж': [4, 7, 7]}, 'гл.2 таблица зависти')
marks = {k: knife(v, F(0), F(9), F(1, 3)) for k, v in P.items()}
ok(marks == {'Ёж': 3, 'Заяц': 2, 'Крот': 2 + F(1, 4)}, 'гл.2 нож')
ok(val(P['Крот'], 2, 9) == 13 and val(P['Крот'], 3, 9) == 9 and val(P['Ёж'], 2, 9) == 14, 'гл.2 остаток')
# обещание 1/n по всем маленьким оценкам, три и четыре участника
small = [v for v in product(range(0, 3), repeat=3) if sum(v)]
for tr in product(small, repeat=3):
    o, _ = last_dim(dict(zip('123', tr)), '123')
    ok(all(3 * val(v, *o[k]) >= sum(v) for k, v in zip('123', tr)), f'гл.2 треть обещана {tr}')
for tr in product([(1, 0, 2), (0, 1, 1), (2, 1, 1), (1, 1, 1), (0, 0, 1), (3, 1, 0)], repeat=4):
    o, _ = last_dim(dict(zip('1234', tr)), '1234')
    ok(all(4 * val(v, *o[k]) >= sum(v) for k, v in zip('1234', tr)), f'гл.2 четверть обещана {tr}')


# ---------- тайные ставки ----------
def sealed(b, lots=None):
    """b[i][j] — ставка i на вещь j → (кому вещи, чистые деньги каждого, остаток кассы). Касса ведётся монетами."""
    N, K = len(b), len(b[0])
    who = [max(range(N), key=lambda i: b[i][j]) for j in range(K)]
    money, kassa = [F(0)] * N, F(0)
    for i in range(N):
        diff = sum(b[i][j] for j in range(K) if who[j] == i) - F(sum(b[i]), N)
        money[i] -= diff
        kassa += diff
    return who, [m + kassa / N for m in money], kassa


w, m, k = sealed([[60], [100]])
ok((w, m, k) == ([1], [40, -40], 20), 'гл.3 телескоп')
w, m, k = sealed([[60], [40]])
ok((w, m, k) == ([0], [-25, 25], 10), 'гл.3 Боря соврал')
b = [rowof(U, x, 'Три вещи на троих', 3) for x in ('Вера', 'Глеб', 'Даша')]
w, m, k = sealed(b)
ok((w, m, k) == ([0, 1, 1], [-40, -30, 70], 90), 'гл.3 наследство')
ok([sum(x) // 3 for x in b] == [80, 90, 40], 'гл.3 доли')
ok([max(x[j] for x in b) - F(sum(x[j] for x in b), 3) for j in range(3)] == [40, 30, 20], 'гл.3 касса по вещам')
for flat in product(range(0, 4), repeat=6):
    b = [flat[:2], flat[2:4], flat[4:]]
    w, m, k = sealed(b)
    ok(k >= 0 and sum(m) == 0, 'гл.3 касса не в минусе')
    ok((k == 0) == all(b[0][j] == b[1][j] == b[2][j] for j in (0, 1)), 'гл.3 касса пуста только при равных ставках')
    ok(all(m[i] + sum(b[i][j] for j in (0, 1) if w[j] == i) >= F(sum(b[i]), 3) for i in range(3)), 'гл.3 доля обещана')


# ---------- места ----------
def seats(p, h):
    """Раздаём по одной: сначала всем, у кого квота ещё не съедена целиком, потом по дробным частям; ничья — стоп."""
    q = [F(x * h, sum(p)) for x in p]
    got = [0] * len(p)
    for i in range(len(p)):
        while got[i] + 1 <= q[i]:
            got[i] += 1
    left = sorted(((q[i] - got[i], i) for i in range(len(p))), reverse=True)
    k = h - sum(got)
    if 0 < k < len(p):
        assert left[k - 1][0] != left[k][0], f'ничья в дробных частях {p} {h}'
    for _, i in left[:k]:
        got[i] += 1
    return got


rnd = lambda p, h: [int(F(x * h, sum(p)) + F(1, 2)) for x in p]
ok(seats([44, 33, 23], 10) == [5, 3, 2] and rnd([44, 33, 23], 10) == [4, 3, 2], 'гл.4 лагерь 1')
ok(seats([37, 36, 27], 10) == [4, 3, 3] and rnd([37, 36, 27], 10) == [4, 4, 3], 'гл.4 лагерь 2')
ok(seats([13, 9, 2], 6) == [3, 2, 1] and seats([13, 9, 2], 7) == [4, 3, 0], 'гл.4 трубы')
ok([[x * h % 24 for x in (13, 9, 2)] for h in (6, 7)] == [[6, 6, 12], [19, 15, 14]], 'гл.4 остатки')
def dhondt(p, h):
    """Правило Джефферсона (д'Ондта): вещи по одной той группе, у которой людей на вещь с учётом новой больше."""
    got = [0] * len(p)
    for _ in range(h):
        q = [F(x, k + 1) for x, k in zip(p, got)]
        assert q.count(max(q)) == 1, 'ничья'
        got[q.index(max(q))] += 1
    return got


ex = [53, 9, 8, 7, 6, 6, 5, 4, 2]
ok(sum(ex) == 100 and F(53 * 10, 100) == F(53, 10) and dhondt(ex, 10)[0] == 7, 'гл.4 квота 5,3 и 7 вещей')
for a, bb, c in product(range(1, 9), repeat=3):      # у этого правила лишняя вещь никого не обделяет
    seq, got, pp = [], [0, 0, 0], (a, bb, c)
    for h in range(1, 10):
        q = [F(x, k + 1) for x, k in zip(pp, got)]
        new = got[:]
        new[q.index(max(q))] += 1
        ok(all(y >= x for x, y in zip(got, new)), 'гл.4 без парадокса Алабамы')
        got = new
for a, bb, c in product(range(1, 15), repeat=3):
    for h in range(1, 12):
        q = [F(x * h, a + bb + c) for x in (a, bb, c)]
        ok(0 <= h - sum(int(x) for x in q) <= 2, 'гл.4 лишних не больше двух')


# ---------- голосование ----------
def ballots(text, start, stop=None):
    """Таблица «сколько | 1-е | 2-е | 3-е» → список отдельных бюллетеней."""
    i = text.index(start)
    out = []
    for l in text[i:].split('\n'):
        m = re.match(r'\| (\d+)(?: \([а-я]+\))? \| ([А-Яа-я]+) \| ([А-Яа-я]+) \| ([А-Яа-я]+) \|', l)
        if m:
            out += [m.groups()[1:]] * int(m.group(1))
        elif out:
            break
    return out


def top(c):
    m = max(c.values())
    w = [x for x in c if c[x] == m]
    return w[0] if len(w) == 1 else None


def firsts(P, among=None):
    among = among or set(P[0])
    c = {x: 0 for x in among}
    for b in P:
        for x in b:
            if x in among:
                c[x] += 1
                break
    return c


def rounds(P):
    c = firsts(P)
    if 2 * max(c.values()) > len(P):
        return top(c)
    s = sorted(c.values(), reverse=True)
    assert len(s) < 3 or s[1] != s[2], 'ничья за второй тур'
    return top(firsts(P, {x for x in c if c[x] >= s[1]}))


def borda(P):
    """Балл за каждого, кого вариант обошёл в бюллетене."""
    c = {x: 0 for x in P[0]}
    for b in P:
        for i, x in enumerate(b):
            for _ in b[i + 1:]:
                c[x] += 1
    return c


def duel(P, a, b):
    return sum(v.index(a) < v.index(b) for v in P)


def condorcet(P):
    return [x for x in P[0] if all(2 * duel(P, x, y) > len(P) for y in P[0] if y != x)]


def agenda(P, order):
    w = order[0]
    for x in order[1:]:
        if 2 * duel(P, x, w) > len(P):
            w = x
    return w


D = ballots(U, 'Девять друзей решают')
ok(len(D) == 9, 'гл.5 девять бюллетеней')
ok(firsts(D) == {'каток': 4, 'кино': 3, 'зоопарк': 2} and top(firsts(D)) == 'каток', 'гл.5 первые места')
ok(rounds(D) == 'кино' and firsts(D, {'каток', 'кино'}) == {'каток': 4, 'кино': 5}, 'гл.5 два тура')
ok(borda(D) == {'каток': 8, 'кино': 8, 'зоопарк': 11}, 'гл.5 Борда')
ok(sum(b[2] == 'каток' for b in D) == 5 and not any(b[2] == 'зоопарк' for b in D), 'гл.5 последние места')
ok(duel(D, 'зоопарк', 'каток') == 5 and duel(D, 'зоопарк', 'кино') == 6 and condorcet(D) == ['зоопарк'], 'гл.6 пары')
G = [('лапта', 'прятки', 'шашки'), ('прятки', 'шашки', 'лапта'), ('шашки', 'лапта', 'прятки')]
ok(all(f'| {a} | {b} | {c} |' in U for a, b, c in G), 'гл.6 бюллетени в тексте')
ok(condorcet(G) == [], 'гл.6 круг')
for o in permutations(G[0]):
    ok(agenda(G, o) == o[2], 'гл.6 побеждает последняя')
# по всем бюллетеням трёх и пяти человек
B3 = list(permutations('ABC'))
for N in (3, 5):
    for P3 in combinations_with_replacement(B3, N):
        w = condorcet(P3)
        res = {agenda(P3, o) for o in B3}
        ok(res == set(w) if w else all(agenda(P3, o) == o[2] for o in B3), 'гл.6 порядок вопросов')
for N in (1, 3, 5, 7):
    for P2 in combinations_with_replacement([('A', 'B'), ('B', 'A')], N):
        ok(top(firsts(P2)) == rounds(P2) == top(borda(P2)), 'гл.5 для двух вариантов правила согласны')
H = [('кино', 'зоопарк', 'каток') if b[0] == 'зоопарк' else b for b in D]
ok(firsts(H)['кино'] == 5 and top(firsts(H)) == 'кино', 'гл.6 хитрость удалась')
H = [('кино', 'каток', 'зоопарк') if b[0] == 'кино' else b for b in D]
ok(borda(H) == {'каток': 11, 'кино': 8, 'зоопарк': 8}, 'гл.6 хитрость не удалась')
ok(duel(H, 'кино', 'каток') == duel(D, 'кино', 'каток') == 5, 'гл.6 пара каток—кино не менялась')
H1 = [('кино', 'зоопарк', 'каток') if b[0] == 'зоопарк' else b for b in D]
ok(firsts(H1) == {'каток': 4, 'кино': 5, 'зоопарк': 0} and duel(H1, 'кино', 'каток') == 5, 'гл.6 посторонний в первых местах')

# ---------- РЕШЕБНИК ----------
fe, lu = rowof(R, 'Фея', '**1.1**', 8), rowof(R, 'Людоед', '**1.1**', 8)
c, me, he = divide(fe, lu, F(0), F(8))
ok((c, val(fe, *me), val(lu, *he), val(lu, *me), he[0]) == (6, 8, 14, 2, 0), '1.1а')
c, me, he = divide(lu, fe, F(0), F(8))
ok((c, val(lu, *me), val(fe, *he), val(fe, *me), he[0]) == (3, 8, 13, 3, 3), '1.1б')
vo, ki = rowof(R, 'Водяной', '**1.2**', 6), rowof(R, 'Кикимора', '**1.2**', 6)
c, me, he = divide(vo, ki, F(0), F(6))
ok((c, val(vo, *me), val(ki, *he), val(ki, *me), he[0]) == (3 + F(2, 3), 5, 22, 14, 0), '1.2')
hv, pl = rowof(R, 'Хвать', '**1.3**', 8), rowof(R, 'Плюх', '**1.3**', 8)


def cunning(pl):
    out = {}
    for cut in range(1, 8):
        a, b_ = val(pl, 0, cut), val(pl, cut, 8)
        out[cut] = None if a == b_ else (val(hv, cut, 8) if a > b_ else val(hv, 0, cut))
    return out


r = cunning(pl)
ok(None not in r.values() and max(r.values()) == 12 and [x for x in r if r[x] == 12] == [2] and r[1] == 2, '1.3.1')
ok(cunning([1] * 8)[2] == 4 and knife(hv, F(0), F(8), F(1, 2)) == 4, '1.3.2')
Q = {k: rowof(R, k, '**2.1**', 10) for k in ('Крокодил', 'Страус', 'Суслик')}
ok(all(sum(v) == 30 for v in Q.values()), '2.1 суммы')
out, log = last_dim(Q, list(Q))
ok(out == {'Суслик': (0, 2), 'Страус': (6, 10), 'Крокодил': (2, 6)}, '2.1 куски')
ok([val(Q[k], *out[k]) for k in Q] == [13, 14, 10] and log == [('Крокодил', 4), ('Страус', 3), ('Суслик', 2)], '2.1 очки')
ok(val(Q['Страус'], 0, 4) == 12 and val(Q['Суслик'], 0, 3) == 12 and val(Q['Страус'], 2, 6) == 10, '2.1 промежуточные')
C = [rowof(R, x, '**2.2**', 3) for x in ('Мурзик', 'Барсик', 'Васька')]
ok([i for i in range(3) if 3 * C[i][i] < sum(C[i])] == [2], '2.2а')
ok([(i, j) for i in range(3) for j in range(3) if C[i][j] > C[i][i]] == [(1, 0), (2, 1)], '2.2б')
free = [p for p in permutations(range(3)) if all(C[i][p[i]] == max(C[i]) for i in range(3))]
ok(free == [(2, 0, 1)], '2.2в единственная раздача')
ok(F(40 - 4, 3) == 12 and F(40 - 16, 3) == 8, '2.3')
w, m, k = sealed([rowof(R, 'Домовой', '**3.1**', 2), rowof(R, 'Леший', '**3.1**', 2)])
ok((w, m, k) == ([0, 1], [-10, 10], 40), '3.1')
w, m, k = sealed([[120], [90], [60]])
ok((w, m, k) == ([0], [-70, 40, 30], 30), '3.2')
ok(sealed([[20], [80]])[1][0] == 25 and sealed([[60], [80]])[1][0] == 35, '3.3.1')
w, m, k = sealed([[60], [40]])
ok(w == [0] and m[0] == -25 and 20 + m[0] == -5 and sealed([[20], [40]])[1][0] == 15, '3.3.2')
ok(all((lambda s: s[1][0] + (20 if s[0] == [0] else 0) >= 10)(sealed([[20], [z]])) for z in range(0, 200)), '3.3 обещание')
ok(seats([21, 18, 11], 15) == [6, 6, 3] and rnd([21, 18, 11], 15) == [6, 5, 3], '4.1')
ok(seats([22, 16, 9, 3], 15) == [6, 5, 3, 1] and rnd([22, 16, 9, 3], 15) == [7, 5, 3, 1], '4.2')
ok(seats([13, 7, 5], 12) == [6, 3, 3] and seats([13, 7, 5], 13) == [7, 4, 2], '4.3')
ok([[x * h % 25 for x in (13, 7, 5)] for h in (12, 13)] == [[6, 9, 10], [19, 16, 15]], '4.3 остатки')
g = ballots(R, '**5.1**')
ok(len(g) == 17 and firsts(g) == {'вой': 7, 'цепи': 6, 'пятки': 4} and rounds(g) == 'цепи', '5.1')
ok(borda(g) == {'вой': 14, 'цепи': 18, 'пятки': 19} and firsts(g, {'вой', 'цепи'})['цепи'] == 10, '5.1 Борда')
g = [('репа', 'тыква', 'редька')] * 6 + [('тыква', 'редька', 'репа')] * 5
ok(top(firsts(g)) == rounds(g) == 'репа' and borda(g) == {'репа': 12, 'тыква': 16, 'редька': 5}, '5.2')
g = ballots(R, '**5.3**')
ok(len(g) == 13 and firsts(g, {'Рыжик', 'Пушок'}) == {'Рыжик': 6, 'Пушок': 7}, '5.3 без Снежка')
ok(top(firsts(g)) == 'Рыжик' and rounds(g) == 'Пушок', '5.3 со Снежком')
g = ballots(R, '**6.1**')
ok(len(g) == 11 and condorcet(g) == ['валенок'] and firsts(g) == {'кактус': 5, 'утюг': 4, 'валенок': 2}, '6.1')
ok(duel(g, 'валенок', 'кактус') == duel(g, 'валенок', 'утюг') == 6 and duel(g, 'кактус', 'утюг') == 7, '6.1 счёт')
g = [('борщ', 'плов', 'кисель', 'шпинат'), ('плов', 'кисель', 'шпинат', 'борщ'), ('кисель', 'борщ', 'плов', 'шпинат')]
ok(all('`' + ' > '.join(x) + '`' in R for x in g), '6.2 бюллетени в тексте')
for o in permutations(g[0]):
    w = agenda(g, o)
    ok(w != 'шпинат', '6.2 шпинат')
    ok((w == 'борщ') == (o.index('борщ') > max(o.index('плов'), o.index('кисель'))), '6.2 борщ после двух')
ok(sum(agenda(g, o) == 'борщ' for o in permutations(g[0])) == 8, '6.2 восемь порядков')
ok([duel(g, 'шпинат', x) for x in ('борщ', 'плов', 'кисель')] == [1, 0, 0], '6.2 счёт шпината')
i = R.index('**6.3**')
g = ballots(R, '**6.3**')
ok(len(g) == 7 and borda(g) == {'грибы': 8, 'каша': 9, 'мухи': 4}, '6.3 честно')
good = [t for t in permutations(('грибы', 'каша', 'мухи')) if top(borda([t] * 2 + g[2:])) == 'грибы']
ok(good == [('грибы', 'мухи', 'каша')], '6.3 единственная хитрость')
h1 = [good[0]] * 2 + g[2:]
ok(borda(h1) == {'грибы': 8, 'каша': 7, 'мухи': 6}, '6.3 после близнецов')
h2 = h1[:2] + [('каша', 'мухи', 'грибы')] * 3 + g[5:]
ok(borda(h2) == {'грибы': 5, 'каша': 7, 'мухи': 9}, '6.3 обе хитрости')
# в ответах стоят те же числа
for s in ('`14 + 18 + 19 = 51 = 17 · 3`', '`12 + 16 + 5 = 33 = 11 · 3`', 'семьи получат 6, 3 и 3, при 13 — 7, 4 и 2', 'хотя у неё 22 очка, а у него 5', 'Северная 6, Южная 5, Западная 3, Восточная 1',
          'Ковёр получает Ахмед и платит 70 монет. Бахтияр получает 40, Вахид 30', 'грибы 8, каша 7, мухи 6'):
    ok(s in R, 'ответ в тексте: ' + s)

# Новые примеры, вопросы и все состояния опытов. Варианты жребия проверяются отдельно.
ok(8 + 2 == 1 + 9 == 10 and '8 из своих 10' in U and '9 из своих 10' in U, 'вишни и шоколад')
enot = [3,5,2,2]
ok([(sum(enot[:i]),sum(enot[i:])) for i in (1,2,3)] == [(3,9),(8,4),(10,2)], 'гл.1 границы')
ok([i for i in range(1,6) if min(sum(L[:i]),sum(L[i:])) >= 6] == [4], 'гл.1 выбор Барсука')
names = ('Заяц','Крот','Ёж')
happy, enough = [], []
for j in range(3,9):
    spans = [(0,2),(2,j),(j,9)]
    rows = [[val(P[p], *s) for s in spans] for p in names]
    ok(all(sum(row) == 18 for row in rows), 'гл.2 весь пирог')
    if all(row[i] >= 6 for i,row in enumerate(rows)):
        enough.append(j)
    if all(row[i] == max(row) for i,row in enumerate(rows)):
        happy.append(j)
        ok(rows == [[6,6,6],[5,8,5],[4,4,10]], 'гл.2 без зависти')
ok(happy == [4] and enough == [4,5,6], 'гл.2 двигаем второй разрез')
for parts in range(2,101):
    ok((1 - F(1,parts))/(parts-1) == F(1,parts), 'гл.2 доля от остатка')
ok([z for z in range(101) if z >= 60/2 and 100-z >= 100/2] == list(range(30,51)), 'гл.3 допустимые доплаты')
ok([z for z in range(30,51) if z-30 == (100-z)-50] == [40], 'гл.3 равный выигрыш')
for bid in range(141):
    for owner in ([0] if bid < 60 else [1] if bid > 60 else [0,1]):
        if owner == 0:
            w, m, k = sealed([[60],[bid]])
            ok(w == [0], 'гл.3 телескоп у Ани')
            value = m[1]
        else:
            w, m, k = sealed([[bid],[60]])
            ok(w == [0], 'гл.3 телескоп у Бори')
            value = 100 + m[0]
        ok(k == F(abs(60-bid),2) and sum(m) == 0, 'гл.3 остаток и выплаты')
        ok((value > 60) == (owner == 1 and bid < 100), 'гл.3 выгодная ставка')
        ok((value >= 50) == (owner == 1), 'гл.3 настоящая доля')
ok(seats([13,9,2],8) == [4,3,1], 'гл.4 восьмая труба')
for h in range(1,25):
    q = [F(p*h,24) for p in (13,9,2)]
    possible = []
    for a in range(h+1):
        for b in range(h+1-a):
            got = [a,b,h-a-b]
            if all(int(x) <= g <= int(x)+1 for x,g in zip(q,got)):
                plus = [x-int(x) for x,g in zip(q,got) if g>int(x)]
                rest = [x-int(x) for x,g in zip(q,got) if g==int(x)]
                if not plus or min(plus) >= max(rest):
                    possible.append(got)
    ok(possible == ([[6,5,1],[7,4,1]] if h == 12 else [seats([13,9,2],h)]), 'гл.4 все варианты жребия')
ok(dhondt(ex,10) == [7,1,1,1,0,0,0,0,0], 'гл.4 все девять групп')
for nums in ((3,2,1),(3,1,0)):
    score = [sum(nums[v.index(x)] for v in D) for x in ('каток','кино','зоопарк')]
    ok(score == ([17,17,20] if nums[1] == 2 else [12,11,13]), 'гл.5 другие баллы')
same = []
for swap in product([False,True],repeat=3):
    new = [((a,c,b) if swap[('каток','кино','зоопарк').index(a)] else (a,b,c)) for a,b,c in D]
    ok(firsts(new) == firsts(D), 'гл.5 первые места прежние')
    ok(rounds(new) == ('каток' if swap[-1] else 'кино'), 'гл.5 второй тур')
    scores = borda(new)
    ok(sum(scores.values()) == 27, 'гл.5 баллы')
    if top(firsts(new)) == rounds(new) == top(scores):
        same.append(swap)
    for x in new[0]:
        ok(sum(duel(new,x,y) for y in new[0] if x != y) == scores[x], 'гл.6 баллы Борда из пар')
ok(same == [(False,True,True),(True,True,True)], 'гл.5 одно решение по всем правилам')
for size in (2,4,6):
    for pair in combinations_with_replacement([('A','B'),('B','A')], size):
        ok(top(firsts(pair)) == rounds(pair) == top(borda(pair)), 'гл.5 ничьи у двоих')
for file, book in (('учебник', U), ('решебник', R)):
    ok(all(book[m.start()-2:m.start()] == '\n\n' for m in re.finditer(r'^[абв12]\) ',book,re.M)), file + ' подпункты')
ok(U.count('**★**') == U.count('<summary>Ответ к ★</summary>') == 7, 'вопросы со звездой')

print('все проверки сошлись:', n)
