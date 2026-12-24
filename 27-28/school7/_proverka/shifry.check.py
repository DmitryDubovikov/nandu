"""Проверка книги «Шифры» (7 класс): шифровки и ответы против независимой модели.
Шифры здесь считаются НЕ формулами текста, а таблицами: сдвиг — прокруткой алфавита по одной букве, умножение —
многократным сложением шагами по кругу, обратный ключ — поиском по всем ключам, степени — умножением по шагам.
Запуск: python3 shifry.check.py [словарь.txt]   (словарь — по слову в строке, для проверки единственности переборов)
"""
import math, os, re, sys
from collections import Counter
from itertools import permutations

HERE = os.path.dirname(os.path.abspath(__file__))
U = open(os.path.join(HERE, '..', 'math7_1_shifry_uchebnik.md')).read()
R = open(os.path.join(HERE, '..', 'math7_1_shifry_reshebnik.md')).read()
USL, OTV = R.split('# Ответы')
AB = 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
n = 0


def ok(c, label):
    global n
    n += 1
    assert c, 'НЕ СХОДИТСЯ: ' + label


def inU(*ss):
    for s in ss: ok(s in U, 'нет в учебнике: ' + s)


def inQ(*ss):
    for s in ss: ok(s in USL, 'нет в условиях: ' + s)


def inA(*ss):
    for s in ss: ok(s in OTV, 'нет в ответах: ' + s)


def krug(c, steps):
    """Идём по кругу по одной букве."""
    for _ in range(steps):
        c = 'А' if c == 'Я' else AB[AB.index(c) + 1]
    return c


def ces(s, k): return ''.join(c if c == ' ' else krug(c, k) for c in s)


def unces(s, k):
    t = {krug(c, k): c for c in AB}
    return ''.join(t.get(c, c) for c in s)


def umn(s, k):
    out = ''
    for c in s:
        if c == ' ': out += c; continue
        z = 'А'
        for _ in range(AB.index(c)): z = krug(z, k)
        out += z
    return out


def vig(s, key):
    out, i = '', 0
    for c in s:
        if c != ' ':
            c = krug(c, AB.index(key[i % len(key)])); i += 1
        out += c
    return out


def unvig(s, key):
    out, i = '', 0
    for c in s:
        if c != ' ':
            c = next(x for x in AB if krug(x, AB.index(key[i % len(key)])) == c); i += 1
        out += c
    return out


def klyuch(ct, pt): return ''.join(next(k for k in AB if vig(p, k) == c) for c, p in zip(ct, pt))


def step(g, e, p):
    z = 1
    for _ in range(e): z = z * g % p
    return z


uzor = lambda w: tuple(w.index(c) for c in w)

# ---------- алфавит в обеих книгах ----------
for T in (U, R):
    for a in range(0, 33, 11):
        ok('| ' + ' | '.join(AB[a:a + 11]) + ' |' in T and '| ' + ' | '.join(map(str, range(a, a + 11))) + ' |' in T, 'таблица')

# ---------- гл. 0–1 ----------
ok([ces('КОТ', k) for k in range(1, 6)] == ['ЛПУ', 'МРФ', 'НСХ', 'ОТЦ', 'ПУЧ'], 'КОТ')
inU('| шифровка | ЛПУ | МРФ | НСХ | ОТЦ | ПУЧ |')
ok(ces('КЛЮЧ ПОД КОВРИКОМ', 9) == 'УФЖА ШЧМ УЧКЩСУЧХ', 'записка'); inU('УФЖА ШЧМ УЧКЩСУЧХ')
inU('| ' + ' | '.join(unces('УФЖА', k) for k in range(1, 10)) + ' |')
inU('| ' + ' | '.join(unces('ХСФХ', k) for k in range(1, 8)) + ' |')
inU(', '.join('`' + unces('ХСФХ', k) + '`' for k in (8, 9, 10)))
ok(ces('НСХ', 3) == 'РФШ', 'ошибка 1')
ok(len({ces(AB, k) for k in range(1, 33)}) == 32 and ces(AB, 33) == AB, '32 ключа')

# ---------- гл. 2 ----------
ok(ces('ПРСТ', 15) == 'ЮЯАБ' and ces('УТЮГ', 15) == 'ВБМС' and ces('ВБМС', 18) == 'УТЮГ', 'утюг')
ok([k for k in range(33) if ces('П', k) == 'Я'] == [16] and ces('Р', 16) == 'А', 'ПРИВЕТ')
ok(all(ces(ces(AB, k), 33 - k) == AB for k in range(1, 33)), 'обратный сдвиг')
ok(ces(ces(AB, 4), 6) == ces(AB, 10), 'двойной сдвиг')

# ---------- гл. 3 ----------
perms = sorted(permutations('АБВ'))
for i in range(3):
    inU('| ' + ' | '.join(p[i] for p in perms) + ' |')
ok(len(str(math.factorial(33))) == 37, '37 цифр')
let = math.factorial(33) / 1e9 / (365.25 * 86400)
ok(1e20 < let < 1e21, 'лет')
SH0 = 'ЗХ КПЬВНЮ ХЗШЦТ Ь ИХНЖ ЬФ ЕИРЁБУ ЙЖЁ КЬПЗЪЩЬ|ХЗ ХЁ ФУЧЁБЬЮ ШБЗ ХУ КЗЮИ ЗЖБУЮЬЖЦ ЩПЗВЩЬ|КЗ ЩПЗВЩУЧ ЧЛ Ь ХУВЮЬ ЁСЗ ХУ ШЁПМУЩЁ|ЗХ ЖКУЮ Й ЖБУПЗЧ ЖИХМИЩЁ У КЗЖЮЁМХЬЭ КЬПЗЪЗЩ|МЁПЪУЮ Й ЮУКЁ'
SH = SH0.translate(str.maketrans('ЗХ', 'ДГ'))
inU(*SH.split('|'))
PT = re.search(r'^ОН ПРИШЁЛ НОЧЬЮ.*$', U, re.M).group(0)
def para(ct, pt):
    """Замена взаимно однозначна и переводит ct в pt."""
    c, p = [re.sub(r'[^А-ЯЁ ]', '', x) for x in (ct, pt)]
    ok([len(w) for w in c.split()] == [len(w) for w in p.split()], 'длины слов')
    c, p = c.replace(' ', ''), p.replace(' ', '')
    d = dict(zip(c, p))
    ok(all(d[a] == b for a, b in zip(c, p)) and len(set(d.values())) == len(d), 'замена однозначна')
    return d, c, p
d, c, p = para(SH.replace('|', ' '), PT)
ok(len(c) == 147, '147 букв')
cnt = Counter(c)
ok([(x, k) for x, k in cnt.most_common(6)] == [('Д', 16), ('У', 13), ('Ь', 12), ('Г', 11), ('Ё', 11), ('Ю', 9)], 'частоты записки')
inU('| буква шифровки | Д | У | Ь | Г | Ё | Ю |', '| сколько раз | 16 | 13 | 12 | 11 | 11 | 9 |')
ok((d['Д'], d['Г'], d['У'], d['Ь'], d['Ё'], d['Ж'], d['Б'], d['Ю'], d['Ц'], d['В']) == tuple('ОНАИЕСТЛЬШ'), 'догадки')
def chast(w): return ''.join(d[x] if x in 'ДГУЬЁ' else '.' for x in w)
ok(chast('ФУЧЁБЬЮ') == '.А.Е.И.' and chast('ДЖБУЮЬЖЦ') == 'О..А.И..' and chast('ГУВЮЬ') == 'НА..И' and chast('ЁСД') == 'Е.О' and chast('ЙЖЁ') == '..Е', 'частичная')

# ---------- гл. 4 ----------
W = 'ОБОРОНОСПОСОБНОСТЬ'
V = vig(W, 'ЛЕС')
inU('| текст | ' + ' | '.join(W) + ' |', '| шифровка | ' + ' | '.join(V) + ' |', '| ключ | ' + ' | '.join(('ЛЕС' * 6)) + ' |')
ok({V[i] for i in range(18) if W[i] == 'О'} == set('ЪУА') and W.count('О') == 7, 'О')
ok(max(Counter(vig(p, 'ЛЕС')).values()) == 9, 'пик 9')
ok(vig('ПРИВЕТ ВСТРЕЧАЙ ПОЕЗД В ПЯТЬ', 'ДЫМ') == 'УЛХЁАЯ ЁМЯФАДДЕ ЬТАФЗ Э ЬГНИ', 'поезд'); inU('УЛХЁАЯ ЁМЯФАДДЕ ЬТАФЗ Э ЬГНИ')
ok(klyuch('УЛХЁАЯ', 'ПРИВЕТ') == 'ДЫМДЫМ', 'ключ ДЫМ')
W = 'КОТПРИВЁЗКОТАККОТУ'; V = vig(W, 'РОЙ')
inU('`' + V + '`', '| текст | ' + ' | '.join(W) + ' |', '| шифровка | ' + ' | '.join(V) + ' |', '| ключ | ' + ' | '.join('РОЙ' * 6) + ' |')
ok([i for i in range(18) if V.startswith('ЫЭЬ', i)] == [0, 9] and [i for i in range(18) if W.startswith('КОТ', i)] == [0, 9, 14] and V[14:17] == 'ФЯБ', 'повторы')
for w in ('СЛОН', 'КЛАД'):
    k = klyuch('ЩЦГЮ', w); ok(vig(w, k) == 'ЩЦГЮ', w); inU(f'ключ `{k}` даёт `{w}`')

# ---------- гл. 5 ----------
ok(umn('ЛИСА', 2) == 'ЧСГА' and {umn(w, 3) for w in ('ЧЕСТЬ', 'МЕСТЬ', 'ВЕСТЬ')} == {'ЁОФЧФ'}, 'умножение')
ok(umn('ЧСГА', 17) == 'ЛИСА' and umn('Г', 31) == 'Ъ', '17')
good = [k for k in range(1, 34) if len(set(umn(AB, k))) == 33]
ok(len(good) == 20 and good == [k for k in range(1, 34) if k % 3 and k % 11], '20 ключей')
inv = {k: [m for m in good if umn(umn(AB, k), m) == AB] for k in good}
ok(all(len(v) == 1 for v in inv.values()) and inv[2] == [17] and inv[7] == [19] and inv[5] == [20], 'обратные')
ok(all((umn(AB[a], k) == umn(AB[b], k)) == ((b - a) % (33 // math.gcd(k, 33)) == 0) for k in range(1, 33) for a in range(33) for b in range(a + 1, 33)), 'склейки')
ok(len({umn(x, 6) for x in 'ВМЧ'}) == 1, 'ключ 6')

# ---------- гл. 6 ----------
P3 = [step(3, e, 17) for e in range(1, 17)]
inU('| ' + ' | '.join(map(str, P3[:8])) + ' |', '| ' + ' | '.join(map(str, P3[8:])) + ' |')
ok(sorted(P3) == list(range(1, 17)), 'все числа')
ok((step(3, 6, 17), step(3, 7, 17), step(11, 6, 17), step(15, 7, 17), 3 ** 42 % 17) == (15, 11, 8, 8, 8), 'обмен')
ok(2187 == 3 ** 7 == 17 * 128 + 11 and 121 == 17 * 7 + 2 and 2 ** 3 == 8, 'квадраты Риты')
ok([step(15, e, 17) for e in range(1, 8)] == [15, 4, 9, 16, 2, 13, 8], 'шаги Бори'); inU('15, 4, 9, 16, 2, 13, 8')
ok(len({17, 3, 15, 11, 6, 7, 8}) == 7 and ces('ШУМ', 8) == 'АЫФ', 'все числа разные; ШУМ'); inU('`АЫФ`', 'Вслух прозвучали 17, 3, 15 и 11')
ok(15 * 11 == 165 and 165 % 17 == 12 == step(3, 13, 17), 'ошибка 1')
ok(P3.index(15) + 1 == 6, 'Флинт находит секрет Риты')

# ---------- РЕШЕБНИК ----------
ok(ces('ЩУКА', 9) == 'ВЬУИ' and ces('ЁРШ', 10) == 'ПЪВ', '1.1'); inQ('ПЪВ'); inA('ВЬУИ', 'ЁРШ')
ok(ces('БАГАЖ СИНИЙ', 9) == 'ЙИЛИП ЪСЦСТ' and unces('ЙИЛИП ЪСЦСТ', 27) == 'ПОСОХ АЧЬЧШ', '1.2'); inQ('ЙИЛИП ЪСЦСТ')
C = 'П ВАБПГРЬ ГЯБГ Т АЯФТРЬХ'; inQ(C)
one = 'АВИКОСУЯ'
ok(len([k for k in range(33) if unces('П', k) in one]) == 8 and [k for k in range(33) if unces('П', k) in one and unces('Т', k) in one] == [1, 17], '1.3 ключи')
ok(unces(C, 17) == 'Я СПРЯТАЛ ТОРТ В ПОДВАЛЕ' and unces(C, 1).startswith('О БЯАОВПЫ'), '1.3')
ok(ces('ЭХО', 14) == 'КГЬ' and unces('МНЖЪЗ', 27) == ces('МНЖЪЗ', 6) == 'ТУМАН', '2.1')
ok(ces(ces('ИГЛА', 20), 25) == 'ФОЧЛ' == ces('ИГЛА', 12) and [k for k in range(33) if ces(ces(AB, 20), k) == AB] == [13], '2.2'); inQ('ФОЧЛ')
C = 'ЦБЭЮТЦНФТР ЭБЕ ЁЭГТЮ ДБДЫДЭЁ'; inQ(C)
ok([k for k in range(33) if unces(C, k).startswith('ДОКЛАДЫВАЮ')] == [19] and unces(C, 19) == 'ДОКЛАДЫВАЮ КОТ УКРАЛ СОСИСКУ', '2.3')
ok(len(list(permutations('АБВГД'))) * 10 == 20 * 60 and math.factorial(10) // 120 == 30240 and math.factorial(10) == 3628800, '3.1')
par = ['БАНАН', 'ШАЛАШ', 'КАРАТ', 'ДОХОД', 'САХАР', 'ПЕТУХ']; inQ(*par)
fit = [w for w in par if uzor(w) == uzor('ЪЁЦЁЪ')]
ok(fit == ['ШАЛАШ', 'ДОХОД'] and [''.join(dict(zip('ЪЁЦЁЪ', w))[x] for x in 'ЦЁЪ') for w in fit] == ['ЛАШ', 'ХОД'], '3.2')
G = re.findall(r'^`([А-ЯЁ ]+)`$', USL[USL.index('**3.3**'):USL.index('## Блок 4')], re.M)
T33 = ' '.join(G)
d, c, p = para(T33, re.search(r'газета: `([^`]+)`', OTV).group(1))
ok(len(c) == 118 and Counter(c).most_common(5) == [('В', 15), ('М', 11), ('Г', 10), ('Я', 10), ('Р', 9)] and p.count('А') == 5, '3.3')
ok([d[x] for x in 'ВМГЯР'] == list('ОНТЕИ') and [a == b for a, b in zip('ОНТЕИ', 'ОЕАИН')] == [True] + [False] * 4, '3.3 гном')
ok([d[x] for x in 'ЙДЛШЮФ'] == list('КПМУЧА') and ''.join(d[x] for x in 'ДЯИЯМЯЭКР') == 'ПЕРЕНЕСЛИ' and 'ВМР' in T33, '3.3 путь')
ok(vig('МОЛОКО', 'МЁД') == 'ЩФПЫРТ' and unvig('ЮБФЪОО', 'МЁД') == 'СЫРНИК', '4.1')
def period(k): return next(q for q in range(1, len(k) + 1) if k == (k[:q] * len(k))[:len(k)])
ok([period(k) for k in ('А' * 10, 'ТОТОТОТО', 'КРОТ')] == [1, 2, 4] and vig(W, 'А' * 10) == W and vig(AB, 'ТОТОТОТО') == vig(AB, 'ТО'), '4.2')
C = re.search(r'`(ОЩТХЧ [^`]+)`', USL).group(1).replace(' ', ''); T = 'ДРАКОН СПИТ ЧУТКО ДРАКОНА БУДИТ ДРАКОНИХА ПОЛОТЕНЦЕМ'
pos = [i for i in range(len(C)) if C.startswith('ОЩТХЧА', i)]
ok(vig(T.replace(' ', ''), 'КИТ') == C and pos == [0, 15, 27] and klyuch('ОЩТХЧА', 'ДРАКОН') == 'КИТКИТ', '4.3')
ok([L for L in range(1, 28) if all((b - a) % L == 0 for a in pos for b in pos)] == [1, 3], '4.3 длина'); inA(T)
ok(umn('ГРИБ', 5) == 'ОТЛЕ' and [umn('ЕАТЧБХ', k) for k in good if umn(umn(AB, 5), k) == AB] == ['БАРСУК'], '5.1'); inQ('ЕАТЧБХ')
ok(set(umn(AB, 22)) == set('АКХ') and [umn(w, 22) for w in ('МАМА', 'ЛИСА', 'ТИХО', 'РЫБА', 'ЖАБА')] == ['ХАХА', 'АААА', 'ХАХА', 'КХХА', 'ХАХА'], '5.2')
gm = lambda m: [k for k in range(1, m) if len({x * k % m for x in range(m)}) == m]
ok(gm(10) == [1, 3, 7, 9] and gm(11) == list(range(1, 11)) and [k for k in range(10) if all(x * 3 * k % 10 == x for x in range(10))] == [7], '5.3')
ok((step(2, 3, 11), step(2, 9, 11), step(6, 3, 11), step(8, 9, 11)) == (8, 6, 7, 7) and len({3, 9, 8, 6, 7}) == 5, '6.1'); inQ('Секрет Крота — 3, секрет Совы — 9')
ok([step(6, e, 11) for e in (1, 2, 3)] == [6, 3, 7] and [step(8, e, 11) for e in (2, 4, 8)] == [9, 4, 5] and 512 == 2 ** 9 == 11 * 46 + 6, '6.1 шаги')
ok([a for a in range(33) if 7 * a % 33 == 2] == [5] and [a for a in range(33) if 7 * a % 33 == 23] == [8] and 23 * 5 % 33 == 2 * 8 % 33 == 16, '6.2')
P2 = [step(2, e, 19) for e in range(1, 19)]
inA(', '.join(map(str, P2)))
ok((P2.index(13) + 1, P2.index(7) + 1) == (5, 6) and step(7, 5, 19) == step(13, 6, 19) == 11 == P2[11] and [step(18, e, 19) for e in (1, 2, 3, 4)] == [18, 1, 18, 1], '6.3')
ans = ['МЁБЁМ', 'ЫУДЪФ', 'ЫЪЮЪЫ', 'ГШЖШГ']; inQ(*ans)
ok([a for a in ans if any(ces('ПОТОП', k) == a for k in range(33))] == ['ЫЪЮЪЫ'] and ces('ПОТОП', 12) == 'ЫЪЮЪЫ', '7.1 Цезарь')
ok([(a, k) for a in ans for k in range(33) if umn('ПОТОП', k) == a] == [('МЁБЁМ', 7)], '7.1 умножение')
vk = [a for a in ans if (lambda k: k[0] == k[3] and k[1] == k[4] and len(set(k[:3])) == 3)(klyuch(a, 'ПОТОП'))]
ok(vk == ['ЫУДЪФ'] and [a for a in ans if uzor(a) == uzor('ПОТОП')] == ['МЁБЁМ', 'ЫЪЮЪЫ', 'ГШЖШГ'], '7.1 Виженер и замена')
ok(ces(umn('ТЮЛЕНЬ', 4), 7) == 'РЯХЪЭЧ' and umn(unces('РЯХЪЭЧ', 7), 25) == 'ТЮЛЕНЬ', '7.2'); inQ('РЯХЪЭЧ')
ok(len({ces(umn(AB, k), s) for k in good for s in range(33)}) == 660, '7.2 ключи')
ok([k for k in range(1, 33) if ces(ces(AB, k), k) == AB] == [] and [k for k in range(2, 33) if umn(umn(AB, k), k) == AB] == [10, 23, 32], '7.3')
ok(klyuch('ЦЯП', 'ЧАЙ') == 'ЯЯЁ' and klyuch('ЦЯП', 'СОК') == 'ЕРЕ', '7.4'); inQ('ЦЯП')
r1 = [step(2, s, 19) for s in (3, 4, 5)]; r2 = [step(r1[2], 3, 19), step(r1[0], 4, 19), step(r1[1], 5, 19)]
fin = [step(r2[2], 3, 19), step(r2[0], 4, 19), step(r2[1], 5, 19)]
ok(r1 == [8, 16, 13] and r2 == [12, 11, 4] and fin == [7, 7, 7] and 7 not in r1 + r2, '7.5')

# ---------- единственность переборов по словарю (если дан) ----------
if len(sys.argv) > 1:
    raw = open(sys.argv[1], 'rb').read()
    try: raw = raw.decode('utf8')
    except UnicodeDecodeError: raw = raw.decode('cp1251')
    S = {w.split()[0].upper() for w in raw.splitlines() if w.strip()}
    slova = lambda C: [k for k in range(33) if all(w in S for w in unces(C, k).split())]
    ok([k for k in range(33) if unces('УФЖА', k) in S] == [9], 'первое слово записки')
    for C in ('ЙИЛИП ЪСЦСТ', 'П ВАБПГРЬ ГЯБГ Т АЯФТРЬХ', 'ЦБЭЮТЦНФТР ЭБЕ ЁЭГТЮ ДБДЫДЭЁ'):
        ok(len(slova(C)) == 1, C + str(slova(C)))
    ok(slova('ХСФХ') == [3, 7], 'ХСФХ: только ТОСТ и ОКНО')
    print('  слова у ХСФХ:', [unces('ХСФХ', k) for k in slova('ХСФХ')], ' у ЙИЛИП:', [unces('ЙИЛИП', k) for k in slova('ЙИЛИП')])
    print('  в словаре:', [w for w in ('ЛАШ', 'ХОД') if w in S])
print(f'всё сходится: {n} проверок')
