from ris import *
import re
PT = {'m': (0, 0), 'l': (-41.6, -24), 'b': (41.6, -24), 'f': (0, 48),
      'ml': (-20.8, -12), 'mb': (20.8, -12), 'mf': (0, 24), 'S': (72, 24)}
ED = [('m', 'ml'), ('ml', 'l'), ('m', 'mb'), ('mb', 'b'), ('m', 'mf'), ('mf', 'f')]
SQ = ('ml', 'mb', 'mf', 'S')
VB = (-60, -44, 146, 106)
IM = (txt(-41.6, -34.5, 'озеро', MUT, 5, '400') + txt(41.6, -34.5, 'мост', MUT, 5, '400')
      + txt(10, 49.7, 'ферма', MUT, 5, '400', 'start') + txt(72, 13.5, 'щит', MUT, 5, '400'))
RAZ = txt(0, -10, 'развилка', MUT, 5, '400')


def sh(m, l, b, f, **kw):
    n = dict(m=m, l=l, b=b, f=f, ml=m + l, mb=m + b, mf=m + f, S=3 * m + l + b + f)
    return schema(PT, ED, nums=n, sq=SQ, over=IM + kw.pop('over', ''), **kw)


V = {}
V['Сколькими способами лесник может заполнить схему указателей? Объясни, как ты их считал.'] = fig(
    svg(schema(PT, ED, sq=SQ, over=IM + RAZ), vb=VB, label='Пустая схема указателей: развилка, три тропы и щит', mw=400), '')
V['Число m входит в каждый из трёх квадратов на тропах: m + l, m + b, m + f.'] = fig(
    svg(schema(PT, ED, sq=SQ, hi=('m',), fill={'m': GOLD},
               labels={'m': 'm', 'l': 'l', 'b': 'b', 'f': 'f', 'ml': 'm + l', 'mb': 'm + b', 'mf': 'm + f', 'S': 'S'},
               hedges=[('m', 'ml'), ('m', 'mb'), ('m', 'mf')], over=IM), vb=VB,
        label='Число развилки m входит в три квадрата', mw=400), 'Число m входит в три квадрата.')
V['Как устроен список: годятся две тройки: 3, 4, 7 и 3, 4, 8.'] = fig(
    row([sh(2, 3, 4, 7), sh(2, 3, 4, 8)], PT, ['3, 4, 7', '3, 4, 8'], vb=VB, label='Две тройки при m = 2'),
    'm = 2: каждая тройка в одном из порядков.')
V['Порядки: у озера стоит любое из трёх чисел тройки, у моста любое из двух других, у фермы последнее.'] = fig(
    row([sh(2, 3, 4, 7, hi=('l', 'b', 'ml', 'mb')), sh(2, 4, 3, 7, hi=('l', 'b', 'ml', 'mb'))], PT,
        ['l = 3, b = 4', 'l = 4, b = 3'], vb=VB, label='Обмен чисел 3 и 4 на концах двух троп'),
    'Числа 3 и 4 поменялись местами ⇒ 5 и 6 в квадратах тоже, а на щите 20.')
V['Как устроен список: годится одна тройка: 2, 4, 6.'] = fig(
    svg(sh(3, 2, 4, 6), vb=VB, label='Тройка 2, 4, 6 при m = 3', mw=340), 'm = 3: тройка 2, 4, 6 в одном из порядков.')
save(V, 'T4_glava_03')

# проверки: ключи и расстояния
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'T4_stranica.md')
par = [re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', x)).strip() for x in open(p).read().split('\n')]
for key in V:
    assert sum(key in x for x in par) == 1, key
names = list(PT)
for i, a in enumerate(names):
    for q in names[i + 1:]:
        assert math.dist(PT[a], PT[q]) >= 2 * 7 + 4, (a, q)
