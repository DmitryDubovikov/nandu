"""Проверка пары 9 «Игры и выигрышные стратегии»: каждое число учебника и ответ решебника — против полного перебора партий.
Перебор знает только правила ходов; ни периодов, ни симметрии, ни разложения на 4, 2, 1 он не знает.
Стратегии из текста отдельно играют против ВСЕХ ответов соперника. Запуск: python3 igry.check.py
"""
import sys
from functools import lru_cache
from itertools import combinations, product

sys.setrecursionlimit(100000)
n = 0


def ok(cond, label):
    global n
    n += 1
    assert cond, 'НЕ СХОДИТСЯ: ' + label


def solver(moves, end=False):
    """win(p) — есть ли выигрыш у того, кто ходит из p. end — чем кончилось для того, кому ходить некуда."""
    @lru_cache(None)
    def win(p):
        q = moves(p)
        return any(not win(x) for x in q) if q else end
    return win


def lengths(moves):
    """Множество всех возможных длин партии."""
    @lru_cache(None)
    def f(p):
        q = moves(p)
        return frozenset(1 + k for x in q for k in f(x)) if q else frozenset([0])
    return f


def good(win, moves, p):
    return sorted(x for x in moves(p) if not win(x))


def strategy(moves, reply, p, me_first, end=False):
    """Играет стратегией reply против всех ходов соперника; True, если выигрывает всегда."""
    @lru_cache(None)
    def play(p, my):
        q = moves(p)
        if not q:
            return end if my else not end
        if my:
            x = reply(p)
            return x in q and play(x, False)
        return all(play(x, True) for x in q)
    return play(p, me_first)


def heap(steps):
    return lambda k: [k - s for s in steps if k >= s]


def split_rect(p):
    out = set()
    for i, (a, b) in enumerate(p):
        rest = p[:i] + p[i + 1:]
        for k in range(1, a):
            out.add(tuple(sorted(rest + ((k, b), (a - k, b)))))
        for k in range(1, b):
            out.add(tuple(sorted(rest + ((a, k), (a, b - k)))))
    return sorted(out)


def nim(p):
    return [tuple(sorted(p[:i] + (k,) + p[i + 1:])) for i in range(len(p)) for k in range(p[i])]


# ---------- УЧЕБНИК ----------
# гл. 1: марки
L = lengths(split_rect)
ok([L(((1, 1),)), L(((1, 2),)), L(((1, 3),)), L(((2, 2),))] == [{0}, {1}, {2}, {3}], 'гл.1 малые листы')
ok(L(((3, 4),)) == {11} and solver(split_rect)(((3, 4),)), 'гл.1 лист 3 × 4: всегда 11 ходов, Первый')


def summa(p):
    out = set()
    for i, j in combinations(range(len(p)), 2):
        rest = p[:i] + p[i + 1:j] + p[j + 1:]
        for v in (p[i] + p[j], abs(p[i] - p[j])):
            out.add(tuple(sorted(rest + (v,))))
    return sorted(out)


@lru_cache(None)
def finals(p):
    return frozenset(p) if len(p) == 1 else frozenset().union(*(finals(x) for x in summa(p)))


ok({v % 2 for v in finals((1, 2, 3, 4, 5, 6))} == {1}, 'гл.1 числа 1…6: последнее нечётно')
ok(1 + 2 + 3 + 4 + 5 + 6 == 21, 'гл.1 сумма')
ok(lengths(heap((1, 2)))(4) == {2, 3, 4}, 'гл.1 куча 4 — не шутка')

ok(finals((1, 2, 3, 4, 5, 6)) == set(range(1, 22, 2)), 'гл.1 ★ все нечётные от 1 до 21')
ok(L(((1, 4),)) == {3}, 'гл.1 полоска из четырёх марок')


# гл. 2: куча
m12 = heap((1, 2))
w12 = solver(m12)
ok([k for k in range(20) if not w12(k)] == [0, 3, 6, 9, 12, 15, 18], 'гл.2 таблица 1–2')
ok(good(w12, m12, 17) == [15], 'гл.2 куча 17: взять 2')
ok(strategy(m12, lambda k: k - k % 3, 17, True), 'гл.2 дополняй до 3')

ok(not strategy(m12, lambda k: max(0, k - 2), 4, True) and good(w12, m12, 4) == [3],
   'вступление: брать 2 по возможности недостаточно')
ok(strategy(m12, lambda k: k - (k % 3 or 1), 16, True), 'гл.2 опыт: соперник выигрывает после неверного хода')

for top in range(1, 9):
    w = solver(heap(range(1, top + 1)))
    ok(all(w(k) == (k % (top + 1) != 0) for k in range(80)), f'гл.2 правило 1…{top}')
    ok(all(len(good(w, heap(range(1, top + 1)), k)) == int(w(k)) for k in range(80)),
       f'гл.2 ★ у каждого плюса единственный ход в минус при ходах 1…{top}')
up = lambda s: [s + d for d in range(1, 6) if s + d <= 40]
wu = solver(up)
ok([s for s in range(41) if not wu(s)] == [4, 10, 16, 22, 28, 34, 40], 'гл.2 счёт до 40')
ok(good(wu, up, 0) == [4], 'гл.2 счёт до 40: назвать 4')

# гл. 3: доска, клетка (x; y) — расстояния до угла
king = lambda p: [q for q in ((p[0] - 1, p[1]), (p[0], p[1] - 1), (p[0] - 1, p[1] - 1)) if min(q) >= 0]
wk = solver(king)
B6 = list(product(range(6), repeat=2))
ok({p for p in B6 if not wk(p)} == {p for p in B6 if p[0] % 2 == p[1] % 2 == 0}, 'гл.3 король')
ok(good(wk, king, (5, 4)) == [(4, 4)] and good(wk, king, (37, 52)) == [(36, 52)], 'гл.3 король: ходы')
ok(wk((1, 1)) and good(wk, king, (1, 1)) == [(0, 0)], 'гл.3 (1; 1)')


def queen(p):
    x, y = p
    return ([(x - k, y) for k in range(1, x + 1)] + [(x, y - k) for k in range(1, y + 1)]
            + [(x - k, y - k) for k in range(1, min(p) + 1)])


wq = solver(queen)
ok({p for p in B6 if not wq(p)} == {(0, 0), (1, 2), (2, 1), (3, 5), (5, 3)}, 'гл.3 ферзь')
ok(good(wq, queen, (5, 4)) == [(2, 1), (5, 3)], 'гл.3 ферзь (5; 4)')

ok(len([p for p in B6 if (0, 0) in queen(p)]) == 15, 'гл.3 из угла три луча по 5 клеток')
ok(set(queen((1, 2))) == {(0, 2), (1, 1), (1, 0), (0, 1)}, 'гл.3 все ходы из (1; 2)')
ok(not wk((2, 2)) and wq((2, 2)), 'гл.3 опыт: у короля и ферзя разные знаки')
ok(all(sum(not wq(p) for p in B6 if p[axis] == i) <= 1 for axis in (0, 1) for i in range(6)),
   'гл.3 ★ в каждой строке и каждом столбце не больше одного минуса')



# гл. 4: лампочки, стулья, код
def lamps(size):
    def f(s):
        out = [s | 1 << i for i in range(size) if not s >> i & 1]
        return out + [s | 3 << i for i in range(size - 1) if not s >> i & 3]
    return f


def mirror(size):
    rev = lambda s: sum(1 << size - 1 - i for i in range(size) if s >> i & 1)
    return lambda s: s | rev(s)


def center_then_mirror(size, centre):
    mr = mirror(size)
    return lambda s: centre if s == 0 else mr(s)


ok(strategy(lamps(9), center_then_mirror(9, 1 << 4), 0, True), 'гл.4 9 лампочек')
ok(strategy(lamps(10), center_then_mirror(10, 3 << 4), 0, True), 'гл.4 10 лампочек')
ok(not strategy(lamps(10), mirror(10), 0, False), 'гл.4 10 лампочек: зеркало Второго ломается')


def chairs(size, ring=False):
    def f(s):
        out = []
        for i in range(size):
            nb = [i - 1, i + 1]
            nb = [j % size for j in nb] if ring else [j for j in nb if 0 <= j < size]
            if not s >> i & 1 and not any(s >> j & 1 for j in nb):
                out.append(s | 1 << i)
        return out
    return f


ok(lengths(chairs(4))(0) == {2}, 'гл.4 4 стула: всегда 2 хода')
ok(not strategy(chairs(4), mirror(4), 0, False) and chairs(4)(2) == [10],
   'гл.4 ★ после стула 2 остаётся стул 4, хотя зеркало не сработало')
ok(good(solver(chairs(6)), chairs(6), 0).count(1) == 1, 'гл.4 6 стульев: крайний стул выигрывает')
ok(lengths(chairs(6))(1) == {2}, 'гл.4 6 стульев: после крайнего ещё ровно 2 хода')
ok(not strategy(chairs(6), mirror(6), 0, False) and solver(chairs(6))(0), 'гл.4 6 стульев: зеркало ломается, выигрывает Первый')
ok(strategy(chairs(7), center_then_mirror(7, 1 << 3), 0, True), 'гл.4 7 стульев: середина и зеркало')


def code(p):          # (сколько цифр написано, сумма)
    return [] if p[0] == 6 else [(p[0] + 1, p[1] + d) for d in range(10)]


@lru_cache(None)
def code_second(p):   # выигрывает ли Второй (сумма делится на 9)
    if p[0] == 6:
        return p[1] % 9 == 0
    r = [code_second(q) for q in code(p)]
    return any(r) if p[0] % 2 else all(r)


ok(code_second((0, 0)), 'гл.4 код')
ok({sum(a + 9 - a for a in t) for t in product(range(10), repeat=3)} == {27}, 'гл.4 код: сумма 27')

# гл. 5: ним
wn = solver(nim)
ok(good(wn, nim, (6, 9)) == [(6, 6)], 'гл.5 6 и 9')
ok(all(wn((a, b)) == (a != b) for a in range(13) for b in range(a, 13)), 'гл.5 две кучи')
ok(sorted(set(nim((1, 2, 3)))) == [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 1, 2), (1, 1, 3), (1, 2, 2)], 'гл.5 все ходы из 1, 2, 3')
T = [t for t in product(range(8), repeat=3) if t[0] <= t[1] <= t[2]]
minus = [t for t in T if t[0] and not wn(t)]
ok(minus[0] == (1, 2, 3) and minus[1] == (1, 4, 5), 'гл.5 первые проигрышные тройки')
ok(sorted(minus, key=lambda t: (t[2], t))[:3] == [(1, 2, 3), (1, 4, 5), (2, 4, 6)], 'гл.5 по порядку большей кучи')
ok(not [t for t in minus if t[2] == 4], 'гл.5 с большей кучей 4 проигрышных нет')
ok(all(wn(t) for t in T if t[0] and len(set(t)) < 3), 'гл.5 две равные и ещё одна — плюс')
parts = lambda k: {4: k in (4, 5, 6, 7), 2: k in (2, 3, 6, 7), 1: k % 2 == 1}
paired = lambda t: all(sum(parts(k)[q] for k in t) % 2 == 0 for q in (4, 2, 1))
ok(all(sum(q for q, v in parts(k).items() if v) == k for k in range(8)), 'гл.5 разложение')
ok(all(wn(t) == (not paired(t)) for t in T), 'гл.5 секрет: все тройки до 7')
big = lambda t: all(sum(k // q % 2 for k in t) % 2 == 0 for q in (16, 8, 4, 2, 1))
ok(all(wn(t) == (not big(t)) for t in product(range(19), repeat=3) if t[0] <= t[1] <= t[2]), 'гл.5 кучки больше 7: части 8 и 16')
ok(good(wn, nim, (2, 4, 5)) == [(1, 4, 5)], 'гл.5 2, 4, 5')
ok(good(wn, nim, (2, 3, 4)) == [(1, 2, 3)], 'гл.5 2, 3, 4')
ok(good(wn, nim, (3, 4, 5)) == [(1, 4, 5)], 'гл.5 3, 4, 5')
ok((1, 4, 5) in good(wn, nim, (4, 5, 6)), 'гл.5 4, 5, 6')
ok(wn((1, 3, 4)) and good(wn, nim, (1, 3, 4)) == [(1, 2, 3)], 'гл.5 1, 3, 4: сумма сходится, а плюс')
ok(sorted(set(nim((1, 4, 5)))) == sorted([(0, 4, 5), (1, 3, 5), (1, 2, 5), (1, 1, 5), (0, 1, 5), (1, 4, 4), (1, 3, 4),
                                          (1, 2, 4), (1, 1, 4), (0, 1, 4)]), 'гл.5 все ходы из 1, 4, 5')
ok(not wn((2, 4, 6)), 'гл.5 2, 4, 6')


def nim_rule(t, pick):
    """Правило хода из текста: самая большая нечётная часть, кучка с ней, исправить части поменьше."""
    odd = [q for q in (16, 8, 4, 2, 1) if sum(k // q % 2 for k in t) % 2]
    cand = [i for i, k in enumerate(t) if k // odd[0] % 2]
    i = cand[pick % len(cand)]
    k = t[i]
    for q in odd:
        k += -q if k // q % 2 else q
    return tuple(sorted(t[:i] + (k,) + t[i + 1:]))


ok(all(nim_rule(t, j) in nim(t) and not wn(nim_rule(t, j))
       for t in product(range(12), repeat=3) if t[0] <= t[1] <= t[2] and wn(t) for j in range(3)), 'гл.5 правило хода')
ok(nim_rule((2, 3, 4), 0) == (1, 2, 3) and nim_rule((4, 5, 6), 2) == (1, 4, 5), 'гл.5 примеры правила')

ok(paired((2, 6, 4)) and (2, 4, 6) not in nim((2, 3, 4)), 'гл.5 ★ увеличить кучку 3 до 6 нельзя')
ok(len(nim((2, 4, 6))) == 12, 'гл.5 двенадцать ходов')
ok(all(wn(t) != paired(t) for t in product(range(8), repeat=4) if t == tuple(sorted(t))),
   'гл.5 правило пар для четырёх кучек')
ok(good(wn, nim, (4, 5, 6)) == [(1, 4, 5), (2, 4, 6), (3, 5, 6)], 'гл.5 опыт: по одному ходу из каждой кучки')


# гл. 6
m123 = heap((1, 2, 3))
wm = solver(m123, end=True)
ok([k for k in range(16) if not wm(k)] == [1, 5, 9, 13], 'гл.6 последний проигрывает')
ok(good(wm, m123, 15) == [13] and good(solver(m123), m123, 15) == [12], 'гл.6 куча 15')
m134 = heap((1, 3, 4))
w134 = solver(m134)
ok([k for k in range(17) if not w134(k)] == [0, 2, 7, 9, 14, 16], 'гл.6 1, 3, 4')
ok(all(w134(k) == (k % 7 not in (0, 2)) for k in range(300)) and not w134(30) and 30 == 7 * 4 + 2, 'гл.6 период 7, куча 30')
ok(w134(5) and good(w134, m134, 5) == [2], 'гл.6 куча 5')

ok(strategy(m123, lambda k: k - (k - 1) % 4, 15, True, end=True), 'гл.6 дополнение до 4 с ядовитым камешком')
ok([w134(i) for i in m134(4)] == [w134(i) for i in m134(11)] == [True, True, False],
   'гл.6 сравнение 4 и 11')


# ---------- РЕШЕБНИК ----------
pile = lambda p: sorted({tuple(sorted(p[:i] + (k, p[i] - k) + p[i + 1:])) for i in range(len(p)) for k in range(1, p[i])})
ok(lengths(pile)((15,)) == {14} and not solver(pile)((15,)), '1.1')
# 1.2: три плитки ломают независимо — у каждой длина партии одна и та же
ok([L((r,)) for r in ((2, 3), (2, 5), (3, 3))] == [{5}, {9}, {8}] and 5 + 9 + 8 == 22, '1.2')


def socks(p):          # (белые, чёрные)
    w, b = p
    return ([(w - 1, b)] if w > 1 else []) + ([(w + 1, b - 2)] if b > 1 else []) + ([(w - 1, b)] if w and b else [])


@lru_cache(None)
def sock_end(p):
    q = socks(p)
    return frozenset([p]) if not q else frozenset().union(*(sock_end(x) for x in q))


ok(sock_end((8, 5)) == {(0, 1)} and lengths(socks)((8, 5)) == {12}, '1.3 (1)')
ok(sock_end((8, 6)) == {(1, 0)}, '1.3 (2)')

ok(good(solver(m123), m123, 26) == [24], '2.1')
lift = lambda f: [f - d for d in range(1, 5) if f - d >= 4]
ok(good(solver(lift), lift, 31) == [29], '2.2')
ok([f for f in range(4, 32) if not solver(lift)(f)] == [4, 9, 14, 19, 24, 29], '2.2 этажи')
w5 = solver(heap(range(1, 6)))
ok([k for k in range(20, 41) if not w5(k)] == [24, 30, 36], '2.3 (1)')
ok([t for t in range(2, 9) if not solver(heap(range(1, t + 1)))(36)] == [2, 3, 5, 8], '2.3 (2)')

snail = lambda p: [q for q in ((p[0] - 1, p[1]), (p[0], p[1] - 1), (p[0], p[1] - 2)) if min(q) >= 0]
ws = solver(snail)
S = {p for p in product(range(5), range(6)) if not ws(p)}
ok(S == {(0, 0), (2, 0), (4, 0), (1, 1), (3, 1), (0, 3), (2, 3), (4, 3), (1, 4), (3, 4)}, '3.1 минусы')
ok(good(ws, snail, (4, 5)) == [(4, 3)], '3.1 ход')
PITS = {(2, 0), (2, 3)}
kingp = lambda p: [q for q in king(p) if q not in PITS]
wp = solver(kingp)
ok({p for p in product(range(5), repeat=2) if p not in PITS and not wp(p)}
   == {(0, 0), (0, 2), (0, 4), (2, 1), (2, 4), (3, 0), (3, 3), (4, 2)}, '3.2 минусы')
ok(good(wp, kingp, (4, 4)) == [(3, 3)] and not wk((4, 4)), '3.2 ход')
knight = lambda p: [q for q in ((p[0] - 2, p[1] - 1), (p[0] - 1, p[1] - 2), (p[0] - 2, p[1] + 1), (p[0] + 1, p[1] - 2))
                    if 0 <= q[0] < 6 and 0 <= q[1] < 6]
wh = solver(knight)
corner = (0, 1, 4, 5)
ok({p for p in B6 if not wh(p)} == set(product(corner, repeat=2)), '3.3 (1) четыре квадрата, 16 клеток')
ok({p for p in B6 if not knight(p)} >= set(product((0, 1), repeat=2)), '3.3 тупики')
ok(good(wh, knight, (3, 5)) == [(1, 4)], '3.3 (2)')


def rugs(r, c):
    dom = [1 << i * c + j | 1 << i * c + j + 1 for i in range(r) for j in range(c - 1)]
    dom += [1 << i * c + j | 1 << (i + 1) * c + j for i in range(r - 1) for j in range(c)]
    return lambda s: [s | d for d in dom if not s & d]


ok(not solver(rugs(4, 4))(0) and strategy(rugs(4, 4), mirror(16), 0, False), '4.1 (а)')
ok(solver(rugs(3, 4))(0) and strategy(rugs(3, 4), center_then_mirror(12, 3 << 5), 0, True), '4.1 (б)')
ok(not solver(chairs(8, True))(0), '4.2 (а)')
ok(strategy(chairs(8, True), lambda s: s | sum(1 << (i + 4) % 8 for i in range(8) if s >> i & 1), 0, False), '4.2 (а) напротив')
ok(lengths(chairs(7, True))(0) == {3}, '4.2 (б) всегда 3 хода')


def houses(goal):      # улица: строка из . К С; выигрывает ли Второй
    @lru_cache(None)
    def second(s):
        if '.' not in s:
            return goal(s)
        r = [second(s[:i] + c + s[i + 1:]) for i in range(8) if s[i] == '.' for c in 'КС']
        return any(r) if s.count('.') % 2 else all(r)
    return second('.' * 8)


even = lambda s: s.count('К') == 4
pal = lambda s: s == s[::-1]
ok(houses(even) and houses(pal), '4.3 (1)')
ok(not houses(lambda s: even(s) and pal(s)), '4.3 (2)')


@lru_cache(None)
def malyar(s, first, x):
    """Стратегия Первого из ответа 4.3 (2) против всех ответов; x — первый ход Первого, first — режим."""
    if '.' not in s:
        return not (even(s) and pal(s))
    if s.count('.') % 2:                      # ходит Второй
        return all(malyar(s[:i] + c + s[i + 1:], (i, c) if first is None else first, x)
                   for i in range(8) if s[i] == '.' for c in 'КС')
    i, c = first
    j = 7 - i if c == 'С' and s[7 - i] == '.' else s.index('.')
    return malyar(s[:j] + 'К' + s[j + 1:], first, x)


ok(all(malyar('.' * x + 'К' + '.' * (7 - x), None, x) for x in range(8)), '4.3 (2) стратегия')

ok(good(wn, nim, (12, 19)) == [(12, 12)], '5.1')
ok(good(wn, nim, (5, 5, 8)) == [(0, 5, 5)], '5.2')
ok(not wn((3, 5, 6)) and good(wn, nim, (3, 5, 7)) == [(2, 5, 7), (3, 4, 7), (3, 5, 6)], '5.3')

m14 = heap((1, 2, 3, 4))
ok(good(solver(m14, end=True), m14, 23) == [21], '6.1')


def bridges(p):        # размеры островных групп: мост соединяет две разные
    return sorted({tuple(sorted(p[:i] + p[i + 1:j] + p[j + 1:] + (p[i] + p[j],))) for i, j in combinations(range(len(p)), 2)})


ok(lengths(bridges)((1,) * 9) == {8} and not solver(bridges)((1,) * 9), '6.2')
ok(good(wq, queen, (4, 6)) == [(3, 5)], '6.3')


def bishops(size):
    cells = list(product(range(size), repeat=2))
    hit = {c: frozenset(d for d in cells if abs(c[0] - d[0]) == abs(c[1] - d[1])) for c in cells}
    free = frozenset(cells)
    refl = {c: (size - 1 - c[0], c[1]) for c in cells}

    @lru_cache(None)
    def holds(fr):     # после любого хода отражение свободно, и дальше тоже
        for c in fr:
            a = fr - hit[c]
            if refl[c] not in a or not holds(a - hit[refl[c]]):
                return False
        return True
    return holds(free)


ok(bishops(4) and bishops(6), '6.4 зеркало работает всегда')

bub = lambda s: [] if s >= 100 else [2 * s, 3 * s, 4 * s]
wb = solver(bub)
ok(good(wb, bub, 1) == [2, 3], '6.5')
ok([s for s in range(1, 100) if not wb(s)] == [2, 3] + list(range(13, 25)), '6.5 промежутки')
m25 = heap((2, 5))
w25 = solver(m25)
ok(not w25(60) and [k for k in range(40, 51) if not w25(k)] == [42, 43, 46, 49, 50], '6.6')
ok(''.join('−+'[w25(k)] for k in range(14)) == '−−++−++' * 2, '6.6 период')
ok(1 in finals((1, 2, 3, 4, 5, 6)) and 21 in finals((1, 2, 3, 4, 5, 6)), 'гл.1 примеры 21 и 1')

# ---------- таблицы и доски в самом тексте ----------
import os
import re
MD = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'math6_9_igry_uchebnik.md')).read()
rows = [re.findall('[+−]', r) for r in re.findall(r'\| тому, кто ходит \|(.*)', MD)]
sgn = lambda w, k: ['−+'[w(i)] for i in range(k)]
ok(rows == [sgn(w12, 10), sgn(wm, 10), sgn(w134, 14)], 'строки знаков в тексте')
boards = [[re.findall('[+−]', r) for r in b.strip().split('\n')[:6]] for b in re.findall(r'```\n(.*?)```', MD, re.S)]
ok(boards == [[['−+'[w((x, y))] for x in range(6)] for y in range(5, -1, -1)] for w in (wk, wq)], 'доски в тексте')

ok(not w134(28) and w134(29), 'гл.6 после 29 взять 1')
RE = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'math6_9_igry_reshebnik.md')).read()
got = [[re.findall('[+−Л]', r) for r in b.strip().split('\n')[:-1]] for b in re.findall(r'```\n(.*?)```', RE, re.S)]
want = [[['Л' if (x, y) in pits else '−+'[w((x, y))] for x in range(a)] for y in range(h - 1, -1, -1)]
        for w, a, h, pits in ((ws, 5, 6, ()), (wp, 5, 5, PITS), (wh, 6, 6, ()))]
ok(got == want, 'доски в ответах решебника')

parts_block = MD.split('| кучка | четвёрки | двойки | единицы |', 1)[1].split('\n\n', 1)[0]
cells = [[s.strip() for s in row.split('|')[1:-1]] for row in parts_block.splitlines()[2:]]
ok(cells == [[str(h)] + [str(q) if parts(h)[q] else '' for q in (4, 2, 1)] for h in (1, 2, 3)],
   'гл.5 столбцы частей в учебнике')
ok([re.findall('[+−]', r) for r in re.findall(r'\| тому, кто ходит \|(.*)', RE)] == [sgn(w25, 14)],
   '6.6 таблица знаков в решебнике')
ok(strategy(m25, lambda k: k - (5 if k % 7 == 5 else 2), 60, False),
   '6.6 ответы Второго против любого хода Первого')
ok(all(strategy(bub, lambda k: k * (start if k == 1 else 2 if 7 <= k <= 12 else 4), 1, True)
       for start in (2, 3)), '6.5 обе стратегии против любого ответа')


print(n, 'проверок — всё сходится')
