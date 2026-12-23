from ris import *
import re
# три круглые клумбы в ряд: соседние перекрываются; места — кружки радиуса R
R, RR, D = 5, 22, 31
C = {'l': (0, 0), 'm': (D, 0), 'r': (2 * D, 0)}
PT = {'l1': (-7, -10), 'l2': (-7, 10), 'p': (D / 2, 0), 'm1': (D, -10), 'm2': (D, 10),
      'q': (1.5 * D, 0), 'r1': (2 * D + 7, -10), 'r2': (2 * D + 7, 10)}
ON = {'l': {'l1', 'l2', 'p'}, 'm': {'p', 'm1', 'm2', 'q'}, 'r': {'q', 'r1', 'r2'}}
S = {'l': 13, 'm': 17, 'r': 15}
GIV = {'p': 4, 'q': 5}
COL = {'l': BLUE, 'm': GREEN, 'r': VIOLET}
VB = (-26, -32, 2 * D + 52, 57)
sums = ''.join(txt(C[k][0], -RR - 4, f'сумма {S[k]}', LAB, 4.4) for k in C)
plain = ''.join(ring(*C[k], RR, INK, 0.7) for k in C) + sums
color = ''.join(ring(*C[k], RR, COL[k], 0.9, 1, 0.10) for k in C) + sums
FILL = {n: COL[k] for k in 'lmr' for n in ON[k] if n not in GIV}
A = {'l1': 1, 'l2': 8, 'm1': 2, 'm2': 6, 'r1': 3, 'r2': 7}
B = {'l1': 3, 'l2': 6, 'm1': 1, 'm2': 7, 'r1': 2, 'r2': 8}


def sch(under=color, **kw):
    return schema(PT, given=GIV, under=under, R=R, fs=5.6, **kw)


V = {}
V['Сколькими способами Бруно может посадить шесть остальных кустов? Объясни, как ты их считал.'] = fig(
    svg(sch(plain), label='Три круглые клумбы, кусты 4 и 5 уже растут на общих частях', mw=420, vb=VB),
    'Клумбы Бруно.')
V['на каждой клумбе два пустых места, и каждое пустое место лежит только на одной клумбе'] = fig(
    svg(sch(fill=FILL, hi=('p', 'q')), label='Пустые места закрашены цветом своей клумбы, общие места обведены',
        mw=420, vb=VB),
    'Пустые места — цветом своей клумбы, места на общих частях обведены.')
V['На средней и правой клумбах при обмене кустов 1 и 8 ничего не меняется'] = fig(
    svg(sch(nums={'l1': 1, 'l2': 8}, fill=FILL, over=swap(PT, 'l1', 'l2', GOLD, 6, R)),
        label='Кусты 1 и 8 на левой клумбе меняются местами', mw=420, vb=VB),
    'Обмен кустов 1 и 8.')
V['годятся две строки из трёх, каждая годная строка задаёт один набор.'] = fig(
    row([sch(nums=A, fill=FILL), sch(nums=B, fill=FILL)], PT, ['первая строка списка', 'третья строка списка'],
        label='Два набора кустов для трёх клумб', mw=760, vb=VB),
    'Два набора.')
V['У набора из третьей строки на каждой клумбе тоже два разных куста и два пустых места'] = fig(
    svg(sch(nums=B, fill=FILL, over=swap(PT, 'l1', 'l2', GOLD, 6, R) + swap(PT, 'm1', 'm2', GOLD, 4, R)
            + swap(PT, 'r2', 'r1', GOLD, 6, R)),
        label='На каждой клумбе два куста меняются местами', mw=420, vb=VB),
    'На каждой клумбе свой обмен.')

# проверки: места внутри своих клумб и вне чужих, не налезают друг на друга; ключи
for k in C:
    for n, p in PT.items():
        d = math.dist(p, C[k])
        assert (d + R + 1 <= RR) if n in ON[k] else (d - R - 1 >= RR), (k, n, d)
P = list(PT.values())
assert min(math.dist(p, q) for i, p in enumerate(P) for q in P[:i]) >= 2 * R + 4
for X in (A, B):
    X = {**X, **GIV}
    assert sorted(X.values()) == list(range(1, 9)) and all(sum(X[n] for n in ON[k]) == S[k] for k in C)
norm = lambda s: re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', s)).strip()
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'T4_stranica.md')).read()
par = [norm(p) for p in re.sub(r'```.*?```', '', src, flags=re.S).split('\n\n') if p[:1] not in '|#-']
for k in V:
    assert norm(k) == k and sum(p.count(k) for p in par) == 1 and norm(src).count(k) == 1, k
save(V, 'T4_glava_07')
