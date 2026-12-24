"""Проверка книги «Кратчайшие пути и сети дорог»: числа учебника и ответы решебника против полного перебора.
Списки дорог читаются из самих MD, поэтому правка условия без правки ответа роняет проверку.
Модели независимы от приёмов глав: расстояния — перебор всех простых путей (не Дейкстра), сети — перебор всех наборов
рёбер (не Краскал), обход рёбер — поиск с возвратом, почтальон — кратчайший обход по состояниям «где стою + что прошёл»,
коммивояжёр — все перестановки. Запуск: python3 puti.check.py
"""
import heapq, os, re
from itertools import combinations, permutations, product
from math import factorial

HERE = os.path.dirname(os.path.abspath(__file__))
UCH = open(os.path.join(HERE, '..', 'math7_3_puti_uchebnik.md')).read()
RES = open(os.path.join(HERE, '..', 'math7_3_puti_reshebnik.md')).read()
USL, OTV = RES.split('# Ответы')
n = 0


def ok(cond, label):
    global n
    n += 1
    assert cond, 'НЕ СХОДИТСЯ: ' + label


def zad(k):
    m = re.search(r'\*\*%s\*\*(.*?)(?=\n\*\*\d\.\d\*\*|\n---|$)' % re.escape(k), USL, re.S)
    return re.sub(r'\s+', ' ', m.group(1)).strip()


def otv(k):
    m = re.search(r'\*\*%s\*\*(.*?)(?=\n\*\*\d\.\d\*\*|\n---|$)' % re.escape(k), OTV, re.S)
    return re.sub(r'\s+', ' ', re.sub(r'\n- ', ' ', m.group(1)))


def says(k, *ss):
    for s in ss:
        ok(s.lower() in otv(k).lower(), f'{k}: в ответе нет «{s}» — {otv(k)}')


def W(s):
    return [(a, b, int(w)) for a, b, w in re.findall(r'([А-Я])–([А-Я]) (\d+)', s)]


def U(s):
    return [(a, b, 1) for a, b in re.findall(r'([А-Я])–([А-Я])(?![–А-Я])', s)]


def A(s):
    return re.findall(r'([А-Я])→([А-Я])', s)


def adj(E, one_way=False):
    G = {}
    for a, b, *w in E:
        w = w[0] if w else 1
        ok(b not in G.get(a, {}), f'дорога {a}{b} повторена')
        G.setdefault(a, {})[b] = w
        G.setdefault(b, {})
        if not one_way:
            G[b][a] = w
    return G


def paths(G, s, f):
    """Все простые пути s → f, от коротких к длинным."""
    out = []

    def go(p, d):
        if p[-1] == f:
            out.append((d, p))
            return
        for v, w in G[p[-1]].items():
            if v not in p:
                go(p + v, d + w)
    go(s, 0)
    return sorted(out)


def d(G, s, f):
    return 0 if s == f else paths(G, s, f)[0][0]


def best(G, s, f):
    P = paths(G, s, f)
    return P[0][0], [p for l, p in P if l == P[0][0]]


def dash(p):
    return '–'.join(p)


def connected(V, E):
    part = {v: {v} for v in V}
    for a, b, *_ in E:
        if part[a] is not part[b]:
            part[a] |= part[b]
            for v in part[b]:
                part[v] = part[a]
    return len(part[min(V)]) == len(V)


def nets(E, must=(), free=()):
    """Все связные наборы дорог любой величины: (цена, набор) по возрастанию цены."""
    V = {x for e in list(E) + list(free) for x in e[:2]}
    out = []
    for k in range(len(E) + 1):
        for c in combinations(E, k):
            if all(m in c for m in must) and connected(V, list(c) + list(free)):
                out.append((sum(e[2] for e in c), sorted(e[0] + e[1] for e in c)))
    return sorted(out)


def deg(E):
    r = {}
    for a, b, *_ in E:
        r[a] = r.get(a, 0) + 1
        r[b] = r.get(b, 0) + 1
    return r


def euler(E):
    """Поиск с возвратом: множество пар (начало, конец) путей, проходящих каждое ребро ровно раз."""
    V = sorted({x for e in E for x in e[:2]})
    res, seen = set(), set()

    def go(s, v, used):
        if (s, v, used) in seen:
            return
        seen.add((s, v, used))
        if used == (1 << len(E)) - 1:
            res.add((s, v))
        for i, (a, b, *_) in enumerate(E):
            if not used >> i & 1 and v in (a, b):
                go(s, b if v == a else a, used | 1 << i)
    for s in V:
        go(s, s, 0)
    return res


def postman(E, s=None, back=True):
    """Кратчайшая прогулка, покрывающая все рёбра: Дейкстра по состояниям (старт, где стою, что пройдено).
    → (длина, множество (начало, конец))."""
    V = sorted({x for e in E for x in e[:2]})
    full = (1 << len(E)) - 1
    q = [(0, x, x, 0) for x in (V if s is None else [s])]
    done, bst, ends = set(), None, set()
    while q:
        l, st, v, used = heapq.heappop(q)
        if bst is not None and l > bst:
            break
        if (st, v, used) in done:
            continue
        done.add((st, v, used))
        if used == full and (v == st or not back):
            bst = l
            ends.add((st, v))
        for i, (a, b, w) in enumerate(E):
            if v in (a, b):
                heapq.heappush(q, (l + w, st, b if v == a else a, used | 1 << i))
    return bst, ends


def walk(E, p):
    """Длина прогулки p (строка вершин) и список пройденных рёбер; ребра нет — ошибка."""
    w = {frozenset(e[:2]): e[2] for e in E}
    es = [frozenset(p[i:i + 2]) for i in range(len(p) - 1)]
    return sum(w[e] for e in es), es


def tours(D, V):
    """Все замкнутые маршруты из V[0], пары «туда и обратно» склеены."""
    seen, out = set(), []
    for q in permutations(V[1:]):
        if q[::-1] in seen:
            continue
        seen.add(q)
        r = V[0] + ''.join(q) + V[0]
        out.append((sum(D[r[i]][r[i + 1]] for i in range(len(V))), r))
    return sorted(out)


def greedy(D, V):
    r = V[0]
    while len(r) < len(V):
        c = sorted((D[r[-1]][v], v) for v in V if v not in r)
        ok(len(c) < 2 or c[0][0] < c[1][0], 'ближайший город не единственный')
        r += c[0][1]
    r += V[0]
    return sum(D[r[i]][r[i + 1]] for i in range(len(V))), r


# ================= УЧЕБНИК =================
glava = lambda k: UCH.split(f'## Глава {k}.')[1].split('\n## ')[0]

G = adj(W('А–Б 2, А–В 9, Б–В 4, В–Г 3'))
ok('А–Б 2, А–В 9, Б–В 4, В–Г 3' in UCH and d(G, 'А', 'В') == 6 and len(G['В']) == 3 and len(G['Г']) == 1, 'введение')

# гл. 1
s = re.search(r'Рейсы: (.*)', UCH).group(1)
G = adj(U(s))
ok(len(G) == 9, 'девять аэропортов')
L, P = best(G, 'А', 'И')
ok(L == 4 and set(P) == {'АБДЖИ', 'АГЕЗИ'}, 'гл.1 перелёты')
ok({v: d(G, 'А', v) for v in G} == dict(А=0, Б=1, В=1, Г=1, Д=2, Е=2, Ж=3, З=3, И=4), 'гл.1 волны')
ok(walk(U(s), 'АБДЕЗИ')[0] == 5, 'гл.1 путь из 5')
ok('Всего три — в Б, Д и Ж.' in glava(1) and L - 1 == 3, 'гл.1 пересадки')
flights = U(s)
ok(all(d(adj([e for e in flights if e != cut]), 'А', 'И') == 4 for cut in flights),
   'гл.1 одного отменённого рейса мало')
ok(d(adj([e for e in flights if e[:2] not in [('Б', 'Д'), ('З', 'И')]]), 'А', 'И') == 5,
   'гл.1 два рейса — пять перелётов')
arrow = adj(list(zip('АБВГД', 'БВГДЕ')) + [('Е', 'Б')], True)
ok(d(arrow, 'А', 'Е') == 5 and d(arrow, 'А', 'Б') == 1, 'гл.1 убывающие пометки по стрелке')
fin = {2: 0}
for k in range(1, 5):                       # все последовательности нажатий длины k
    for keys in product('xm', repeat=k):
        v = 2
        for c in keys:
            v = 2 * v if c == 'x' else v - 3
            if v <= 0:
                break
        if v > 0 and v not in fin:
            fin[v] = k
ok([sorted(v for v in fin if fin[v] == k) for k in range(5)] == [[2], [4], [1, 8], [5, 16], [10, 13, 32]], 'гл.1 калькулятор')

# гл. 2–4, 6: долина
lists = [m for m in re.findall(r'- (А–Б 6, А–В 11.*?)\.', UCH)]
ok(len(lists) == 4 and len(set(lists)) == 1, 'список дорог долины одинаков во всех главах')
E = W(lists[0])
G = adj(E)
dist = {v: d(G, 'А', v) for v in sorted(G)}
ok(dist == dict(А=0, Б=6, В=9, Г=7, Д=10, Е=15, Ж=20), 'гл.2 расстояния')
ok(best(G, 'А', 'Ж') == (20, ['АБГДЖ']), 'гл.3 путь')
ok(all(abs(dist[a]-dist[b]) <= w for a,b,w in E), 'гл.2 проверка пометок по рёбрам')
for length in range(1, 19):
    variant = adj([(a, b, length if a+b == 'ГЖ' else w) for a,b,w in E])
    ok(d(variant, 'А', 'Ж') == min(7 + length, 20), 'гл.2 опыт, дорога Г–Ж')
    ok(d(variant, 'А', 'В') == 9 and d(variant, 'А', 'Д') == 10, 'гл.2 опыт, соседи Г')
ok(walk(E, 'АБГЖ')[0] == 21 and min(len(p) for _, p in paths(G, 'А', 'Ж')) == 4, 'гл.2 три дороги')
# таблица пометок: пометка = самый короткий путь, у которого все промежуточные сёла закрыты
order, table = 'АБГВДЕЖ', {}
for k in range(1, 8):
    cl = set(order[:k])
    row_ = {}
    for v in 'БВГДЕЖ':
        c = [l for l, p in paths(G, 'А', v) if set(p[:-1]) <= cl]
        row_[v] = min(c) if c else None
    table[order[k - 1]] = row_
    if k < 7:
        op = [(row_[v], v) for v in 'БВГДЕЖ' if v not in cl and row_[v] is not None]
        ok(min(op)[1] == order[k], 'гл.2 порядок закрытия')
for v in order:
    r = [c.strip() for c in re.search(r'\| %s, %d \|(.*)\|\n' % (v, dist[v]), glava(2)).group(1).split('|')]
    for c, u in zip(r, 'БВГДЕЖ'):
        if c == '':
            ok(order.index(u) < order.index(v), f'гл.2 пустая клетка {v}{u}')
        else:
            ok(c.strip('*') == ('—' if table[v][u] is None else str(table[v][u])), f'гл.2 таблица {v}{u}')
            ok(('*' in c) == (u == v), f'гл.2 жирное {v}{u}')
D2 = {'А': {'Б': 2, 'В': 3}, 'В': {'Б': -2}, 'Б': {}}
ok(paths(D2, 'А', 'Б') == [(1, 'АВБ'), (2, 'АБ')], 'гл.2 доплата')

# «почему закрытую не пересматривают»: все выходы из {А, Б, Г}
out = {(a, b): dist[a] + w for a in 'АБГ' for b, w in G[a].items() if b not in 'АБГ'}
ok(len(out) == 7 and min(out.values()) == 9, 'гл.2 выходы')
for (a, b), s in out.items():
    r = re.search(r'\| выходим из.*?\| %s, %d \|(.*?)\|\n' % (a, dist[a]), glava(2), re.S).group(1)
    ok(f'{b}: `{dist[a]} + {G[a][b]} = {s}`' in r, f'гл.2 выход {a}{b}')
ok({v: min(s for (a, b), s in out.items() if b == v) for v in 'ВДЕЖ'} == dict(В=9, Д=10, Е=15, Ж=21), 'гл.2 пометки = минимумы')

# гл. 3 Б
E3 = W(re.search(r'- (А–Б 4, А–В 6.*?)\.', glava(3)).group(1))
G3 = adj(E3)
ok([d(G3, 'А', v) for v in 'БВГДЕ'] == [4, 6, 9, 10, 11], 'гл.3 пометки')
ok([len(best(G3, 'А', v)[1]) for v in 'БВГДЕ'] == [1, 2, 3, 2, 5], 'гл.3 число путей')
ok(all(dash(p) in glava(3) for p in best(G3, 'А', 'Е')[1]), 'гл.3 все пути выписаны')
for length in range(1, 7):
    variant = adj([(a, b, length if a+b == 'ГЕ' else w) for a,b,w in E3])
    distance, ways = best(variant, 'А', 'Е')
    ok((distance, len(ways)) == ((10, 3) if length == 1 else (11, 5) if length == 2 else (11, 2)),
       'гл.3 опыт, расстояние и число путей')
zero = [('А', 'Б', 4), ('Б', 'В', 0)]
for path in ('АБ', 'АБВБ', 'АБВБВБ'):
    ok(dash(path) in glava(3) and walk(zero, path)[0] == 4, 'гл.3 повторы с нулевой длиной')

# гл. 4
N = nets(E)
ok(sum(e[2] for e in E) == 88 and N[0][0] == 28 and N[1][0] > 28, 'гл.4 сеть 28')
ok(N[0][1] == sorted(['БГ', 'ВГ', 'ГД', 'АБ', 'ВЕ', 'ЕЖ']), 'гл.4 состав')
for length, count in [(2, 1), (3, 2)]:
    triangle = nets([('А', 'Б', 2), ('Б', 'В', length), ('А', 'В', 3)])
    ok(sum(price == triangle[0][0] for price, _ in triangle) == count, 'гл.4 одинаковые длины')
T = adj([e for e in E if e[0] + e[1] in N[0][1]])
ok(paths(T, 'А', 'Ж') == [(25, 'АБГВЕЖ')], 'гл.4 вдоль кабеля')
used = {frozenset(p[i:i + 2]) for v in 'БВГДЕЖ' for p in best(G, 'А', v)[1] for i in range(len(p) - 1)}
ok(used == {frozenset(x) for x in ('АБ', 'БГ', 'ВГ', 'ГД', 'ГЕ', 'ДЖ')} and sum(e[2] for e in E if frozenset(e[:2]) in used) == 30, 'гл.4 сеть путей 30')
six = sorted(E, key=lambda e: e[2])[:6]
ok(sum(e[2] for e in six) == 23 and not connected(set('АБВГДЕЖ'), six) and all('Ж' not in e[:2] for e in six), 'гл.4 шесть коротких')

big = set('АБВГД')
ok({(e[0] + e[1], e[2]) for e in E if (e[0] in big) != (e[1] in big)} == {('ВЕ', 7), ('ГЕ', 8), ('ДЖ', 10), ('ГЖ', 14)}, 'гл.4 выходы из куска')
E5 = [(a, b, 5 if a + b == 'ЕЖ' else w) for a, b, w in E]
ok('ЕЖ' in nets(E5)[0][1] and sorted(E5, key=lambda e: e[2])[4][:2] == ('Е', 'Ж'), 'гл.4 будь Е–Ж 5')

# гл. 5
K = [('О', 'С'), ('О', 'С'), ('О', 'Ю'), ('О', 'Ю'), ('О', 'В'), ('С', 'В'), ('Ю', 'В')]
ok(deg(K) == dict(О=5, С=3, Ю=3, В=3) and not euler(K), 'гл.5 мосты')
two = list(combinations('АБВ', 2)) + list(combinations('ГДЕ', 2))
ok(set(deg(two).values()) == {2} and not euler(two), 'гл.5 два треугольника')
F = U('А–Б, А–В, Б–В, Б–Г, В–Г, Г–Д, Г–Е, Д–Е')
ok('А–Б, А–В, Б–В, Б–Г, В–Г, Г–Д, Г–Е, Д–Е' in glava(5), 'гл.5 список')
ok(euler(F) == {('Б', 'В'), ('В', 'Б')} and deg(F) == dict(А=2, Б=3, В=3, Г=4, Д=2, Е=2), 'гл.5 росчерк')
for p, m in (('БАВГБВ', 5), ('БАВГДЕГБВ', 8)):
    es = walk(F, p)[1]
    ok(len(es) == len(set(es)) == m, 'гл.5 ' + p)

# гл. 6
E6 = W(re.search(r'- (А–Б 3, Б–В 4.*?)\.', glava(6)).group(1))
ok(sum(e[2] for e in E6) == 27 and postman(E6)[0] == 34 and postman(E6, 'А')[0] == 34, 'гл.6 А')
l, es = walk(E6, 'АБВГАВБА')
ok(l == 34 and len(set(es)) == 5, 'гл.6 А маршрут')
ok(deg(E) == dict(А=2, Б=4, В=4, Г=5, Д=3, Е=3, Ж=3), 'гл.6 степени')
ok(postman(E, 'А')[0] == 100, 'гл.6 снег 100')
l, e = postman(E, None, back=False)
ok(l == 91 and e == {('Е', 'Ж'), ('Ж', 'Е')}, 'гл.6 без возврата 91')
ok([d(G, *x) for x in ('ГД', 'ЕЖ', 'ГЕ', 'ДЖ', 'ГЖ', 'ДЕ')] == [3, 9, 8, 10, 13, 11], 'гл.6 пары')

XK = dict(К=0, Л=3, М=5, Н=8)
pk = lambda *p: sum(abs(XK[a] - XK[b]) for a, b in p)
ok((pk('ЛМ', 'КН'), pk('КЛ', 'МН'), pk('КМ', 'ЛН')) == (10, 6, 10), 'гл.6 вдоль дороги')
side = W(glava(6).split('Длины участков ')[1].split('.')[0]) + [('Л', 'Р', 5), ('Р', 'М', 5)]
ok('объезд через Р длиной `5 + 5 = 10`' in glava(6) and
   deg(side) == dict(К=1, Л=3, М=3, Н=1, Р=2), 'гл.6 контрпример с четырьмя нечётными вершинами')
side_map = adj(side)
ok(all(pk((a,b)) == d(side_map,a,b) for a,b in combinations(XK, 2)), 'гл.6 объезд сохраняет расстояния')
ok(postman(side)[0] == sum(w for _,_,w in side) + 6, 'гл.6 самый короткий повтор')
ok([best(G, *p)[1] for p in ('ГЖ','ДЕ')] == [['ГДЖ'], ['ДГЕ']], 'гл.6 общий участок Г–Д')
ok(postman(E, 'А', back=False)[0] > 91, 'гл.6 заданный старт')

# гл. 7
D7 = {}
for r in re.findall(r'\| \*\*([А-Д])\*\* \|(.*)\|', glava(7)):
    D7[r[0]] = {v: int(c) for v, c in zip('АБВГД', r[1].split('|')) if c.strip() != '—'}
ok(all(D7[a][b] == D7[b][a] for a in D7 for b in D7[a]), 'гл.7 симметрия')
T7 = tours(D7, 'АБВГД')
ok(len(T7) == 12 and T7[0][0] == 38 and T7[1][0] > 38 and T7[0][1] in ('АВБДГА', 'АГДБВА'), 'гл.7 лучший')
ok(greedy(D7, 'АБВГД') == (45, 'АВДГБА'), 'гл.7 жадный')
for l, r in T7:
    ok(any(re.search(r'%s \| (\*\*)?%d\b' % (dash(q), l), glava(7)) for q in (r, r[::-1])), 'гл.7 таблица ' + r)
for k, v in ((5, '12'), (10, '181 440'), (15, '43 589 145 600'), (20, '60 822 550 204 416 000')):
    ok(f'{factorial(k - 1) // 2:,}'.replace(',', ' ') == v and f'| {k} | {v} |' in glava(7), f'гл.7 {k} городов')
ok(len({min(q, q[::-1]) for q in permutations(range(7))}) == factorial(7) // 2, '(n − 1)! : 2 при n = 8')
ok(11.5 < factorial(14) / 2e6 / 3600 < 12.5 and 1900 < factorial(19) / 2e6 / 3600 / 24 / 365.25 < 1950, 'гл.7 время')
ok('`3 + 4 + 5 = 12`' in glava(7) and '`9 + 4 + 3 = 16`' in glava(7)
   and 3+4+5 == 12 < 16 == 9+4+3, 'гл.7 разная цена направлений')

# ================= РЕШЕБНИК =================
G = adj(U(zad('1.1')))
ok(best(G, 'А', 'З') == (4, ['АВГЖЗ']) and len(G) == 8, '1.1')
ok({k: ''.join(v for v in sorted(G) if d(G, 'А', v) == k) for k in range(5)} == {0: 'А', 1: 'БВ', 2: 'ГД', 3: 'ЕЖ', 4: 'З'}, '1.1 волны')
says('1.1', '`4`', 'А–В–Г–Ж–З')
G = adj(A(zad('1.2')), True)
ok(best(G, 'А', 'Ж') == (3, ['АБГЖ']) and best(G, 'Ж', 'А') == (4, ['ЖЕВДА']) and len(G) == 7, '1.2')
says('1.2', '`3`', '`4`', 'Ж→Е→В→Д→А')
G = adj([(a, b) for a, b in re.findall(r'([А-Я]) и ([А-Я])', zad('1.3').split('Суслик,')[0])])
ok(len(G) == 7, '1.3 семь')


def spread(s):
    know, t, last = {s}, 0, s
    while len(know) < len(G):
        new = {v for u in know for v in G[u]} - know
        know |= new
        t, last = t + 1, new
    return t, last


ok(spread('А') == (4, {'Е'}), '1.3 из А')
ok(best(G, 'А', 'Е') == (4, ['АБВГЕ']) and 'А–Б–В–Г–Е' in otv('1.3'), '1.3 середина пути')
ok({v: spread(v)[0] for v in G if spread(v)[0] <= 2} == {'В': 2}, '1.3 центр')
ok(max(len(G[v]) for v in G) == len(G['Б']) == 4, '1.3 друзья')
says('1.3', '`4` минуты', 'узнает Е', 'суслику В')

G = adj(W(zad('2.1')))
ok([d(G, 'А', v) for v in 'БВДГЕ'] == [2, 7, 8, 9, 18] and len(G) == 6, '2.1')
says('2.1', 'Б `2`, В `7`, Д `8`, Г `9`, Е `18`')
G = adj(W(zad('2.2')))
T = sorted((l + 5 * ('Г' in p[1:-1]), p) for l, p in paths(G, 'А', 'Е'))
ok(T[0] == (17, 'АВДЕ') and T[1][0] > 17 and best(G, 'А', 'Е') == (14, ['АБГЕ']), '2.2')
ok(all(l > 17 for l, p in T if 'Г' in p) and (18, 'АБДЕ') in T, '2.2 через Г')
says('2.2', '`17`', 'А–В–Д–Е')
vals = {'В': set(), 'Г': set(), 'Д': set()}     # все карты: дороги между В, Г, Д и неизвестным селом Е, 0 = дороги нет
for ws in product((0, 1, 2, 3, 4, 9), repeat=6):
    e = [(a, b, w) for (a, b), w in zip(combinations('ВГДЕ', 2), ws) if w]
    H = {v: 99 for v in 'ВГДЕ'} | {'В': 5, 'Г': 9, 'Д': 7}
    for _ in range(4):
        for a, b, w in e:
            H[a], H[b] = min(H[a], H[b] + w), min(H[b], H[a] + w)
    for v in vals:
        vals[v].add(H[v])
ok(vals == {'В': {5}, 'Г': {6, 7, 8, 9}, 'Д': {6, 7}}, '2.3')
says('2.3', '`5` км', '`6`, `7`, `8` или `9`')
example = W(otv('2.3').split('Возьмём пять дорог ')[1].split('.')[0])
for length in range(4):
    variant = adj(example + ([('В', 'Г', length)] if length else []))
    ok([d(variant, 'А', v) for v in 'БВГД'] == [2, 5, 5+length if length else 9, 7], '2.3 четыре карты')

s = zad('3.1')
G = adj(W(s.split('Пометки')[0]))
ok({v: d(G, 'А', v) for v in 'БВГДЕЖ'} == {a: int(b) for a, b in re.findall(r'([Б-Ж]) (\d+)', s.split('Пометки')[1])}, '3.1 пометки')
ok(best(G, 'А', 'Ж') == (12, ['АВБДЕЖ']), '3.1')
says('3.1', 'А–В–Б–Д–Е–Ж')
G = adj(W(zad('3.2')))
ok(len(G) == 7 and best(G, 'А', 'Ж')[0] == 14 and [len(best(G, 'А', v)[1]) for v in 'ГБВДЕЖ'] == [1, 1, 2, 3, 2, 5], '3.2')
ok([d(G, 'А', v) for v in 'ГБВДЕЖ'] == [3, 4, 4, 7, 7, 14], '3.2 пометки')
says('3.2', '`5` вечеров')
E = W(zad('3.3'))
G = adj(E)
l, P = best(G, 'А', 'Ж')
ok(l == 9 and set(P) == {'АБДЖ', 'АБГДЖ', 'АВГДЖ'}, '3.3 пути')
ok(set.intersection(*[set(walk(E, p)[1]) for p in P]) == {frozenset('ДЖ')}, '3.3 общая')
ok(best(adj([e for e in E if e[:2] != ('Д', 'Ж')]), 'А', 'Ж') == (16, ['АВЕЖ']), '3.3 объезд')
ok([d(G, 'А', v) for v in 'БВГДЖЕ'] == [3, 4, 7, 8, 9, 11], '3.3 пометки')
says('3.3', 'Д–Ж', '`16` вёрст')

N = nets(W(zad('4.1')))
ok(N[0] == (40, sorted(['ВД', 'АВ', 'АБ', 'ВГ', 'ЕЖ', 'ДЖ'])) and N[1][0] > 40, '4.1')
says('4.1', '`40`')
N = nets(W(zad('4.2')), free=[('В', 'Д')])
ok(N[0] == (17, sorted(['ГЕ', 'ГД', 'АГ', 'БВ'])) and N[1][0] > 17, '4.2')
says('4.2', '`17`')
E = W(zad('4.3'))
N, M = nets(E), nets(E, must=[('А', 'Г', 11)])
ok(N[0] == (23, sorted(['БЕ', 'ДЕ', 'АБ', 'ГД', 'ВГ'])) and M[0][0] == 28 and M[1][0] > 28, '4.3')
ok(set(N[0][1]) - set(M[0][1]) == {'ГД'}, '4.3 отказ от Г–Д')
says('4.3', '`23`', '`5` сундуков', 'Г–Д за 6')

E = U(zad('5.1'))
ok(euler(E) == {('Б', 'Д'), ('Д', 'Б')} and len(E) == 9, '5.1')
ok([deg(E)[v] for v in 'АБВГДЕ'] == [2,3,4,4,3,2], '5.1 степени')
es = walk(E, 'БАВБГВДГЕД')[1]
ok(len(es) == len(set(es)) == 9 and 'Б–А–В–Б–Г–В–Д–Г–Е–Д' in otv('5.1'), '5.1 путь')
R = [('двор', 'кухня'), ('двор', 'зал'), ('двор', 'зал'), ('кухня', 'зал'), ('кухня', 'спальня'), ('кухня', 'чулан'), ('спальня', 'зал'), ('зал', 'чулан')]
ok('двор–кухня, ещё две двери двор–зал, кухня–зал, кухня–спальня, кухня–чулан, спальня–зал, зал–чулан' in zad('5.2'), '5.2 условие')
ok(euler(R) == {('двор', 'зал'), ('зал', 'двор')} and deg(R) == dict(двор=3, кухня=4, зал=5, спальня=2, чулан=2), '5.2')
says('5.2', '`зале`', '`дворе`')
K5, K6 = list(combinations('абвгд', 2)), list(combinations('абвгде', 2))
ok(len(euler(K5)) == 5 and not euler(K6) and (len(K5), len(K6)) == (10, 15), '5.3')
says('5.3', '`10` и `15`')

E = W(zad('6.1'))
G = adj(E)
ok(sum(e[2] for e in E) == 41 and postman(E)[0] == 47 and best(G, 'В', 'Д') == (6, ['ВАЕД']), '6.1')
ok([v for v, k in deg(E).items() if k % 2] == ['В', 'Д'] or {v for v, k in deg(E).items() if k % 2} == {'В', 'Д'}, '6.1 нечётные')
says('6.1', '`47`', 'А–В, А–Е и Д–Е')
E = W(zad('6.2'))
G = adj(E)
ok(sum(e[2] for e in E) == 49 and postman(E, 'А')[0] == 58, '6.2')
ok({v for v, k in deg(E).items() if k % 2} == set('АБВЕ'), '6.2 нечётные')
ok([d(G, *x) for x in ('БВ', 'АЕ', 'АВ', 'БЕ', 'АБ', 'ВЕ')] == [3, 9, 7, 8, 4, 5], '6.2 пары')
ok(best(G, 'А', 'Б')[1] == ['АГБ'] and best(G, 'В', 'Е')[1] == ['ВДЕ'], '6.2 повтор')
says('6.2', '`58`', 'не прав', '`49 + 12 = 61`')
E = W(zad('6.3'))
l, e = postman(E, None, back=False)
ok(sum(x[2] for x in E) == 47 and l == 51 and e == {('Б', 'В'), ('В', 'Б')} and not euler(E), '6.3')
ok({v for v, k in deg(E).items() if k % 2} == set('АБВГ'), '6.3 нечётные')
ok([d(adj(E),a,b) for a,b in combinations('АБВГ',2)] == [6,6,4,5,9,9], '6.3 расстояния в парах')
says('6.3', '`51`', 'в Б и закончит в В')

D = adj(W(zad('7.1')))
T = tours(D, 'АБВГ')
ok([l for l, _ in T] == [32, 36, 40] and greedy(D, 'АБВГ') == (36, 'АВГБА'), '7.1')
says('7.1', '`4` км')
D = adj(W(zad('7.2')))
T = sorted((sum(D[r[i]][r[i + 1]] for i in range(4)), r) for r in ('А' + ''.join(q) + 'Д' for q in permutations('БВГ')))
ok(len(T) == 6 and T[0] == (27, 'АВБГД') and T[1][0] > 27, '7.2')
says('7.2', '`6` маршрутов', '`27`', *[f'{dash(r)} {l}' for l, r in T])
r7 = len({min(q, q[::-1]) for q in permutations(range(7))})
r9 = sum(q[0] < q[-1] for q in permutations(range(9)))
ok(r7 == 2520 and r7 // 60 == 42 and r9 == 181440 == 72 * r7 and 48 < r9 / 3600 < 72, '7.3')
says('7.3', '`2520`', '42 минуты', '`72`', '181 440')

wave, front, lev = {(0, 0)}, {(0, 0)}, [['a1']]
while front:
    front = {(x + i, y + j) for x, y in front for i, j in product((-2, -1, 1, 2), repeat=2)
             if abs(i) != abs(j) and 0 <= x + i < 4 and 0 <= y + j < 4} - wave
    wave |= front
    lev.append(sorted('abcd'[x] + str(y + 1) for x, y in front))
for k in range(1, 6):
    ok(f'{k} — ' + ', '.join(lev[k]) in otv('8.1'), f'8.1 волна {k}: {lev[k]}')
ok('d1' in lev[5] and 'd4' in lev[2] and lev[6] == [], '8.1')
ride = re.findall(r'[a-d][1-4]', otv('8.1').split('Пример пути — ')[1].split('.')[0])
ok(len(ride) == 6 and ride[0] == 'a1' and ride[-1] == 'd1' and all(
    sorted(abs(ord(i)-ord(j)) for i,j in zip(a,b)) == [1,2] for a,b in zip(ride,ride[1:])), '8.1 ход за ходом')
E = W(zad('8.2'))
G = adj(E)
N = nets(E)
ok(best(G, 'А', 'Е') == (15, ['АБГДЕ']) and N[0] == (19, sorted(['ДЕ', 'БГ', 'ГД', 'ВГ', 'АВ'])), '8.2 1–2')
ok(sum(e[2] for e in E) == 60 and all(postman(E, s)[0] == 66 for s in 'АБВГДЕ') and best(G, 'Б', 'Д') == (6, ['БГД']), '8.2 3')
says('8.2', '`15`', '`19`', '`66`')
ok([d(G, 'А', v) for v in 'ВБГДЕ'] == [7,8,10,14,15], '8.2 порядок закрытия')
B = re.findall(r'(\d)–(\d)', zad('8.3'))
ok(len(B) == 7 and euler(B) == {('5', '6'), ('6', '5')}, '8.3 концы')
ok([b for b in B if any(s == f for s, f in euler([x for x in B if x != b]))] == [('5', '6')], '8.3 кольцо')
ch = re.findall(r'(\d)–(\d)', otv('8.3').split('Например:')[1].split('.')[0])
ok(sorted(tuple(sorted(x)) for x in ch) == sorted(B) and all(ch[i][1] == ch[i + 1][0] for i in range(6)), '8.3 цепочка')
E = W(zad('8.4'))
N = nets(E)
ok(N[0] == (35, sorted(['БД', 'БВ', 'ВГ', 'ДЕ', 'АБ', 'ЕЖ'])) and sum(e[2] for e in E) == 102, '8.4')
says('8.4', '`67`')

print(f'✓ проверок: {n}')
