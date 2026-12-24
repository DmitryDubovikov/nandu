"""Проверка пары «Двоичные числа и коды»: числа учебника и ответы решебника против перебора.
Модели не знают формул из текста: вопросы — оптимальная игра (динамика по числу вариантов), коды — перебор всех слов и всех ошибок.
Таблицы и цитируемые строки читаются из самих MD. Запуск: python3 kody.check.py
"""
import os
import re
from functools import lru_cache
from itertools import combinations, product

HERE = os.path.dirname(os.path.abspath(__file__))
U = open(os.path.join(HERE, '..', 'math7_2_kody_uchebnik.md')).read()
R = open(os.path.join(HERE, '..', 'math7_2_kody_reshebnik.md')).read()
TASKS, ANS = R.split('# Ответы')
n = 0


def ok(cond, label):
    global n
    n += 1
    assert cond, 'НЕ СХОДИТСЯ: ' + label


def has(text, *ss):
    for s in ss:
        ok(s in text, f'нет в тексте: {s}')


words = lambda k: [''.join(p) for p in product('01', repeat=k)]
dist = lambda a, b: sum(x != y for x, y in zip(a, b))
even = lambda w: w.count('1') % 2 == 0


def flip(w, places):
    """Места считаются с 1."""
    return ''.join(('1' if c == '0' else '0') if i in places else c for i, c in enumerate(w, 1))


def errs(w, k):
    return [flip(w, p) for p in combinations(range(1, len(w) + 1), k)]


# ---------- глава и блок 1 ----------
@lru_cache(None)
def q(m):
    """Наименьшее число вопросов на m вариантов при лучшей игре и худших ответах."""
    return 0 if m == 1 else 1 + min(max(q(a), q(m - a)) for a in range(1, m // 2 + 1))


ok([max(m for m in range(1, 200) if q(m) <= k) for k in range(5)] == [1, 2, 4, 8, 16], 'гл.1 таблица')
ok(q(100) == 7, 'гл.1 сто чисел')


def halves(m):
    s = [m]
    while m > 1:
        m = max(m // 2, m - m // 2)
        s.append(m)
    return s


ok(halves(100) == [100, 50, 25, 13, 7, 4, 2, 1], 'гл.1 деление пополам')
ok([a for a in range(1, 100) if 1 + max(q(a), q(100-a)) <= 7] == list(range(36, 65)),
   'гл.1 все первые вопросы опыта')
has(U, '| 100 | 50 | 25 | 13 | 7 | 4 | 2 | 1 |')
ok(q(60) == 6 and halves(60) == [60, 30, 15, 8, 4, 2, 1], '1.1')
ok(1 + max(q(50), q(70)) == 8 and 1 + max(q(57), q(63)) == 7 and 120 - 57 == 63, '1.2')
ok(halves(63) == [63, 32, 16, 8, 4, 2, 1], '1.2 большая часть')
ok(q(64) == 6 and q(65) == 7 and q(8) == 3, '1.3')


# ---------- глава и блок 2 ----------
def subsets(ws):
    """Набор гирь (строка, тяжёлая слева) → сумма; полный перебор."""
    ws = sorted(ws, reverse=True)
    return {''.join(map(str, p)): sum(a * w for a, w in zip(p, ws)) for p in product((0, 1), repeat=len(ws))}


for k in range(1, 9):
    s = subsets([2 ** i for i in range(k)])
    ok(sorted(s.values()) == list(range(2 ** k)), f'гл.2 {k} гирь: каждое число ровно одним набором')
S = {v: b for b, v in subsets([1, 2, 4, 8, 16, 32, 64, 128]).items()}
num = lambda b: subsets([2 ** i for i in range(len(b))])[b]
for v, b in ((45, '101101'), (50, '110010'), (6, '110'), (77, '1001101'), (86, '1010110')):
    ok(S[v].lstrip('0') == b and num(b) == v, f'{v} = {b}')
has(U, '`45 = 32 + 8 + 4 + 1 = 101101₂`', '`110010₂ = 32 + 16 + 2 = 50`')
ok(all(num(w) + num(flip(w, range(1,7))) == 63 for w in words(6)), 'гл.2 дополнение')
ok(dist(S[15], S[16]) == 5 and dist(S[16], S[17]) == 1, 'гл.2 переходы между числами')
ok(num('1111') == 15 and num('110010'[::-1]) == 19, 'гл.2 ошибки')
for i, name in enumerate(('гиря 4', 'гиря 2', 'гиря 1')):
    has(U, f'| {name} | ' + ' | '.join(S[v][-3:][i] for v in range(8)) + ' |')
sq = [m for m in range(1, 120) if num(S[m].lstrip('0') + '0') == 52]
ok(sq == [26] and num('110100' + '1') == 105, '2.2')
has(ANS, '`11010₂`', '`110100₂`', '`1101001₂`')
ok([num(w) for w in ('11010','110100','1101001')] == [26, 52, 105], '2.2 три записи')
bags = lambda ws: {sum(c) for r in range(1, len(ws) + 1) for c in combinations(ws, r)}
ok(sum([1, 2, 4, 8, 16, 32, 27]) == 90 and bags([1, 2, 4, 8, 16, 32, 27]) == set(range(1, 91)), '2.3 семь мешков')
ok(sum(1 for r in range(1, 7) for _ in combinations(range(6), r)) == 63 < 90, '2.3 шесть мешков')


# ---------- глава и блок 3 ----------
def card(w, top):
    """Числа, в наборе гирь которых есть гиря w."""
    W = [2 ** i for i in range(8)]
    pos = sorted(W, reverse=True).index(w)
    return [m for m in range(1, top + 1) if S[m][pos] == '1']


for name, w in (('первая', 1), ('вторая', 2), ('третья', 4), ('четвёртая', 8)):
    has(U, f'| {name} | ' + ', '.join(map(str, card(w, 15))) + ' |')


def guess(on, off, top):
    return [m for m in range(1, top + 1) if all(m in card(w, top) for w in on) and all(m not in card(w, top) for w in off)]


ok(guess([1, 4, 8], [2], 15) == [13] and guess([1, 8], [2, 4], 15) == [9] and guess([4], [1, 2, 8], 15) == [4], 'гл.3')
ok(len({tuple(m in card(2 ** i, 50) for i in range(6)) for m in range(1, 51)}) == 50 and len(words(5)) < 50, 'гл.3 до 50')
patterns = {tuple(m in card(w, 15) for w in (1,2,4,8)) for m in range(1, 16)}
ok(set(product((False, True), repeat=4)) - patterns == {(False,)*4}, 'гл.3 свободно только четыре «нет»')
c8 = card(8, 31)
has(ANS, '`' + ', '.join(map(str, c8)) + '`')
ok(guess([1, 2, 16], [4, 8], 31) == [19], '3.1')
ok([m for m in range(1, 32) if len(on := [w for w in (1, 2, 4, 8, 16) if m in card(w, 31)]) == 4 and {1, 4, 16} < set(on)] == [23, 29], '3.2')
ok(len(words(7)) < 200 <= sum(2 ** i for i in range(8)) and len({tuple(m in card(2 ** i, 200) for i in range(8)) for m in range(1, 201)}) == 200, '3.3 карточек')
ok(len(card(1, 200)) == 100 and len(card(128, 200)) == 73, '3.3 чисел')


# ---------- глава и блок 4 ----------
def parses(s, code):
    if not s:
        return ['']
    return [c + rest for c, w in code.items() if s.startswith(w) for rest in parses(s[len(w):], code)]


def unique(code, L=11):
    return all(len(parses(s, code)) <= 1 for k in range(1, L + 1) for s in words(k))


def nopref(code):
    v = list(code.values())
    return all(not b.startswith(a) for i, a in enumerate(v) for j, b in enumerate(v) if i != j)


new = {'В': '0', 'Л': '10', 'П': '110', 'С': '111'}
bad = {'В': '0', 'Л': '1', 'П': '01', 'С': '10'}
ok(len(words(5)) == 32 < 33 <= len(words(6)), 'гл.4 алфавит')
ok(sorted(parses('01', bad)) == ['ВЛ', 'П'] and unique(new) and nopref(new), 'гл.4 коды')
ok(parses('00100110111', new) == ['ВВЛВПС'], 'гл.4 а')
ln = lambda s, code: sum(len(code[c]) for c in s)
ok(ln('ВВВВЛВВВПВВВС', new) == 18 and 2 * len('ВВВВЛВВВПВВВС') == 26 and 'ВВВВЛВВВПВВВС'.count('В') == 10, 'гл.4 б')
ok(ln('ЛПЛПС', new) == 13, 'гл.4 проигрыш')
ok(all(2*len(t) - ln(t, new) == t.count('В')-t.count('П')-t.count('С')
       for t in product(new, repeat=6)), 'гл.4 выигрыш')
ok(parses('0010011011', new) == [] and parses('001', {'А': '0', 'Б': '01'}) == ['АБ'], 'гл.4 разрезы')
ok(unique({'А': '0', 'Б': '01'}) and not nopref({'А': '0', 'Б': '01'}), 'гл.4 правило не необходимо')
ok(len(words(4)) < 20 <= len(words(5)) and 5 * 12 == 60, '4.1')
owl = {'А': '0', 'М': '01', 'У': '10'}
ok(sorted(parses('010', owl)) == ['АУ', 'МА'], '4.2 два чтения')
ok([a for a in words(1) + words(2) if nopref({'А': a, 'М': '01', 'У': '10'})] == ['00', '11'], '4.2 замены')
rep = 'Е' * 12 + 'С' * 5 + 'Б' * 2 + 'Ч'
hc = {'Е': '0', 'С': '10', 'Б': '110', 'Ч': '111'}
ok(ln(rep, hc) == 31 and 2 * len(rep) == 40, '4.3 длина')
h2 = {'Е': '0', 'С': '1', 'Б': '110', 'Ч': '111'}
ok(set(parses('110', h2)) == {'Б', 'ССЕ'} and set(parses('111', h2)) == {'Ч', 'ССС'}, '4.3 совет')
ok({'БССЕ', 'ССЕБ'} <= set(parses('110110', h2)), '4.3 одинаковые количества, разный порядок')
ok(all(len(parses(w, {'Е': '0', 'С': '1', 'Б': w})) > 1 for k in range(1, 7) for w in words(k)), '4.3 другое слово')

# ---------- глава и блок 5 ----------
par = lambda w: next(w + c for c in '01' if even(w + c))
ok([par(w) for w in ('00', '01', '10', '11')] == ['000', '011', '101', '110'], 'гл.5 таблица')
ok(dist('000', '010') == 1 and dist(par('00'), par('01')) == 2, 'гл.5 постоянный ноль')
ok(errs('011', 1) == ['111', '001', '010'], 'гл.5 порча 011')
for w in map(par, words(5)):
    for k in range(1, 7):
        ok(all(even(e) == (k % 2 == 0) for e in errs(w, k)), 'гл.5 чётность числа ошибок')
ok(errs('10110', 1) == ['00110', '11110', '10010', '10100', '10111'] and all(map(even, errs('10110', 1))), 'гл.5 пять слов')
ok(not even('10110') and even('01100') and flip('00000', (2, 3)) == '01100', 'гл.5 разбор')
ds = lambda s: sum(map(int, s))
ok([c for c in '0123456789' if ds('5281' + c) % 10 == 0] == ['4'] and ds('25814') == ds('52814') == 20, 'гл.5 пропуск')
ok(all((ds('52814') - int('52814'[i]) + d) % 10 for i in range(5) for d in range(10) if d != int('52814'[i])), 'гл.5 одна цифра')
ok(par('101100')[-1] == '1' and [w for w in '1101001 0111000 1111110 1000101'.split() if not even(w)] == ['0111000', '1000101'], '5.1')
w8 = [par(w) for w in words(7)]
ok(all(not even(e) for w in w8 for e in errs(w, 5)) and all(even(e) for w in w8 for e in errs(w, 6)), '5.2')
post = lambda s: sum(int(c) * (3 if i % 2 else 1) for i, c in enumerate(s))
ok([c for c in '0123456789' if post('3816' + c) % 10 == 0] == ['4'] and post('38160') == 46, '5.3 цифра')
sw = set()
for t in product('0123456789', repeat=5):
    s = ''.join(t)
    if t[1] < t[2] and post(s) % 10 == 0 and post(s[0] + s[2] + s[1] + s[3:]) % 10 == 0:
        sw.add(t[1] + t[2])
ok(sorted(sw) == ['05', '16', '27', '38', '49'], '5.3 перестановка')


# ---------- глава и блок 6 ----------
def tables(md):
    """Все таблицы из 0 и 1 с подписанными строками."""
    out, cur = [], []
    for ln_ in md.split('\n') + ['']:
        c = [x.strip(' *') for x in ln_.strip('|').split('|')] if ln_.startswith('|') else None
        if c and re.fullmatch(r'\d|контроль', c[0]) and len(c) in (5, 6) and all(x in '01' and x for x in c[1:]):
            cur.append(c[1:])
        else:
            if len(cur) >= 4:
                out.append([[int(x) for x in r] for r in cur])
            cur = []
    return out


odd = lambda T: ([i + 1 for i, r in enumerate(T) if sum(r) % 2], [j + 1 for j, c in enumerate(zip(*T)) if sum(c) % 2])


def fl(T, cells):
    return [[v ^ ((i + 1, j + 1) in cells) for j, v in enumerate(r)] for i, r in enumerate(T)]


tu, tr = tables(U.split('## Глава 6')[1].split('## Глава 7')[0]), tables(TASKS.split('## Блок 6')[1])
ok(len(tu) == 2 and len(tr) == 1, 'таблицы найдены')
ok(odd(tu[0]) == ([], []) and odd(tu[1]) == ([3], [5]) and [sum(r) for r in tu[1]] == [2, 4, 1, 2, 0]
   and [sum(c) for c in zip(*tu[1])] == [2, 2, 2, 2, 1], 'гл.6 таблицы')
for bits in product((0, 1), repeat=9):                              # угол по строке и по столбцу одинаков
    D = [bits[i:i + 3] for i in (0, 3, 6)]
    ok(sum(sum(r) % 2 for r in D) % 2 == sum(sum(c) % 2 for c in zip(*D)) % 2, 'гл.6 угол')
cells5 = [(i, j) for i in range(1, 6) for j in range(1, 6)]
T0 = tu[0]
ok(all(odd(fl(T0, {c})) == ([c[0]], [c[1]]) for c in cells5), 'гл.6 одна ошибка')
two = {frozenset(p): odd(fl(T0, set(p))) for p in combinations(cells5, 2)}
ok(all(v != ([], []) for v in two.values()), 'гл.6 две ошибки замечены')
ok({p for p, v in two.items() if v == ([1, 3], [2, 4])} == {frozenset({(1, 2), (3, 4)}), frozenset({(1, 4), (3, 2)})}, 'гл.6 две пары')
ok(odd(fl(fl(T0, {(1, 4), (3, 2)}), {(1, 2), (3, 4)})) == ([], []), 'гл.6 ошибка 2')
ok(odd(tr[0]) == ([2], [3]) and list(map(sum, tr[0])) == [2, 1, 2, 2]
   and list(map(sum, zip(*tr[0]))) == [2, 2, 1, 2], '6.1 место')
ok([''.join(map(str, r[:3])) for r in fl(tr[0], {(2, 3)})[:3]] == ['110', '011', '100'] and odd(fl(tr[0], {(2, 3)})) == ([], []), '6.1 коврик')
ok(sorted(map(sorted, (p for p, v in two.items() if v == ([], [2, 4])))) == [[(i, 2), (i, 4)] for i in range(1, 6)], '6.2')
Z = [[0] * 4 for _ in range(4)]
cells4 = [(i, j) for i in range(1, 5) for j in range(1, 5)]
cnt = [sum(odd(fl(Z, set(p))) == ([], []) for p in combinations(cells4, k)) for k in range(1, 5)]
ok(cnt == [0, 0, 0, 36], '6.3')


# ---------- глава и блок 7 ----------
def D(code):
    return min(dist(a, b) for a, b in combinations(code, 2))


def notices(code):
    """Наибольшее m: любые от 1 до m ошибок дают не слово кода."""
    m = 0
    while m < len(code[0]) and all(e not in code for w in code for e in errs(w, m + 1)):
        m += 1
    return m


def fixes(code):
    """Наибольшее m: шары радиуса m вокруг слов не пересекаются."""
    m = 0
    while m < len(code[0]):
        seen = {}
        for w in code:
            for k in range(m + 2):
                for e in errs(w, k):
                    if seen.setdefault(e, w) != w:
                        return m
        m += 1
    return m


for a, b in (('000', 3), ('111', 3)):
    has(U, f'| отличий от `{a}` | ' + ' | '.join(str(dist(a, w)) for w in '000 001 010 100 011 101 110 111'.split()) + ' |')
ok(dist('0110', '0011') == 2, 'гл.7 расстояние')
ok(all(dist(par(a), par(b)) == dist(a, b) + dist(a, b)%2 for a, b in combinations(words(5), 2)),
   'гл.7 расстояние после дописывания бита чётности')
rows = [(notices(['0' * d, '1' * d]), fixes(['0' * d, '1' * d])) for d in range(2, 6)]
ok(rows == [(1, 0), (2, 1), (3, 1), (4, 2)] and D(['0', '1']) == 1, 'гл.7 таблица d')
for d in range(2, 6):                                               # и для любых кодов из 3 слов длины 5
    for c in combinations(words(5), 3):
        if D(c) == d and c[0] == '00000':
            ok(notices(c) >= d - 1 and fixes(c) == (d - 1) // 2, 'гл.7 правило на всех кодах')
ok([dist(x, y) for x, y in combinations(['0000', '0011', '1111'], 2)] == [2, 4, 2] and D(['0000', '0011', '1111']) == 2, 'гл.7 код из трёх слов')
ok('1101' == S[13][-4:] and [13 in card(w, 15) for w in (1, 2, 4, 8)] == [True, False, True, True], 'гл.3 ответы зрителя')
mars = ['00000', '01011', '10101', '11110']
ok([dist(a, b) for a, b in combinations(mars, 2)] == [3, 3, 4, 4, 3, 3] and fixes(mars) == 1, 'гл.7 марсоход')
ok([dist('10100', w) for w in mars] == [2, 5, 1, 2] and [dist('11000', w) for w in mars] == [2, 3, 3, 2], 'гл.7 приём')
bear = ['000000', '111100', '001111', '110011']
ok({dist(a, b) for a, b in combinations(bear, 2)} == {4} and notices(bear) == 3 and fixes(bear) == 1, '7.1 код')
ok([dist('101100', w) for w in bear] == [3, 1, 3, 5], '7.1 слово')
ok(fixes(['0000', '1111']) == 1 and dist('0011', '0000') == dist('0011', '1111') == 2 and
   min(k for k in range(1, 9) if fixes(['0' * k, '1' * k]) >= 2) == 5, '7.2')
good = [k for k in range(2, 9) if any(D(c) >= 2 for c in combinations(words(3), k))]
ok(max(good) == 4 and [c for c in combinations(words(3), 4) if D(c) >= 2] ==
   [('000', '011', '101', '110'), ('001', '010', '100', '111')], '7.3')

# ---------- глава и блок 8 ----------
IN = {1: 'ABC', 2: 'AB', 3: 'AC', 4: 'BC', 5: 'A', 6: 'B', 7: 'C'}
broken = lambda w: ''.join(c for c in 'ABC' if sum(w[p - 1] == '1' for p in IN if c in IN[p]) % 2)
code = [w for w in words(7) if broken(w) == '']                     # все слова, где в каждом круге чётно
enc = lambda m: [w for w in code if w.startswith(m)]
ok(len(code) == 16 and all(len(enc(m)) == 1 for m in words(4)) and D(code) == 3 and fixes(code) == 1 and notices(code) == 2, 'гл.8 код')
ok(enc('1011') == ['1011001'], 'гл.8 1011')
ok(all(broken(flip(w, (p,))) == IN[p] for w in code for p in IN) and len(set(IN.values())) == 7, 'гл.8 таблица кругов')


def near(w):
    return [c for c in code if dist(c, w) <= 1]


ok(near('0100011') == ['0110011'] and broken('0100011') == 'AC', 'гл.8 разбор')
ok(16 * 7 == 112 > len(words(6)) and 16 * 8 == len(words(7)), 'гл.8 счёт слов')
has(U, '`1011001 → 1101001 → 1100001`')
ok(flip('1011001', (2, 3)) == '1101001' and near('1101001') == ['1100001']
   and dist('1011001', '1100001') == D(code), 'гл.8 пример ближайших слов')
ok(broken(flip('1011001', (2, 3))) == 'BC' == IN[4] and dist(flip('1011001', (2, 3, 4)), '1011001') == 3, 'гл.8 две ошибки')
ok(all(broken(e) for w in code for e in errs(w, 2)), 'гл.8 две ошибки замечены')
ok(all(dist(near(e)[0], w) == 3 for w in code for e in errs(w, 2)), 'гл.8 две ошибки чинятся неверно')
ok(enc('1101') == ['1101010'], '8.1 а')
ok(broken('0101110') == 'BC' and near('0101110') == ['0100110'], '8.1 б')
ok(broken('1001101') == 'C' and near('1001101') == ['1001100'], '8.2 а')
ok([p for p in combinations(range(1, 8), 2) if broken(flip('1001101', p)) == ''] == [(1, 2), (3, 5), (4, 6)], '8.2 б')
ok(2 ** 5 * (1 + 8) == 288 > len(words(8)), '8.3 а')
def counts(w):
    return [sum(int(w[i-1]) for i in IN if c in IN[i]) for c in 'ABC']


ok(counts('0101110') == [2, 3, 1] and counts('1001101') == [2, 2, 3], '8.1 и 8.2 подсчёт по кругам')
ok(counts('0110011') == [2, 2, 2], 'гл.8 проверка исправления')
sets4 = [s for s in product((0, 1), repeat=4) if any(s)]
ok(len(sets4) == 15 and sum(sum(s) == 1 for s in sets4) == 4 and 15 - 4 == 11, '8.3 б')

# У каждого из 2¹¹ сообщений и всех его однобитных искажений свой адрес.
# Перебираем все пятнадцатибитовые слова, удовлетворяющие четырём проверкам.
groups = [[i for i, checks in enumerate(sets4) if checks[j]] for j in range(4)]
good15 = [w for w in words(15) if all(sum(int(w[i]) for i in g) % 2 == 0 for g in groups)]
data = [i for i, checks in enumerate(sets4) if sum(checks) > 1]
ok(len(good15) == len({tuple(w[i] for i in data) for w in good15}) == 2**11, '8.3 все сообщения')
received = {e for w in good15 for e in [w] + errs(w, 1)}
ok(len(received) == len(good15) * 16 == 2**15, '8.3 любая одиночная ошибка исправима')
ok(len(re.findall(r'^\*\*[1-8]\.[1-3]\*\*', TASKS, re.M)) == 24
   and all(TASKS.count(f'**{i}.{j}**') == ANS.count(f'**{i}.{j}**') == 1
           for i in range(1, 9) for j in (1, 2, 3)), 'все 24 задачи и ответа на месте')

print(f'сходится: {n} проверок')
