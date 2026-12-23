from ris import *
import re
R = 8
PT = {'t': (0, 0), 'l': (-34, 27), 'r': (34, 27), 'll': (-51, 56), 'lr': (-17, 56), 'rl': (17, 56), 'rr': (51, 56)}
ED = [('t', 'l'), ('t', 'r'), ('l', 'll'), ('l', 'lr'), ('r', 'rl'), ('r', 'rr')]
VB = (-66, -21, 132, 92)
KR = (f"<line x1='0' y1='-17' x2='0' y2='{-R}' stroke='{INK}' stroke-width='0.6'/>"
      f"<line x1='-9' y1='-17' x2='9' y2='-17' stroke='{INK}' stroke-width='1.4'/>")   # крючок
LB = {'t': '2x', 'l': 'x', 'r': '6x', 'll': '3x', 'lr': '4x', 'rl': '18x', 'rr': '24x'}
OT = {'t': 26, 'l': 13, 'r': 78, 'll': 39, 'lr': 52, 'rl': 234, 'rr': 312}


def rost(p, q, k):
    """Стрелка на нити p → q (к большему весу) и множитель k рядом с нитью, снаружи от середины ветви."""
    (x1, y1), (x2, y2) = PT[p], PT[q]
    d = math.dist(PT[p], PT[q]); ux, uy = (x2 - x1) / d, (y2 - y1) / d
    ex, ey = x2 - ux * R, y2 - uy * R
    bx, by = ex - ux * 3.6, ey - uy * 3.6
    s = (f"<polygon points='{ex:.2f},{ey:.2f} {bx - uy * 1.7:.2f},{by + ux * 1.7:.2f} "
         f"{bx + uy * 1.7:.2f},{by - ux * 1.7:.2f}' fill='{GOLD}'/>")
    nx, ny = -uy, ux
    if ny > 0: nx, ny = -nx, -ny                       # подпись над нитью
    return s + txt((x1 + x2) / 2 + nx * 6, (y1 + y2) / 2 + ny * 6 + 1.8, f'· {k}', GOLD, 5)


ST = [('l', 't', 2), ('t', 'r', 3), ('l', 'll', 3), ('l', 'lr', 4), ('r', 'rl', 3), ('r', 'rr', 4)]


def sh(**kw):
    return schema(PT, ED, R=R, under=KR, **kw)


V = {}
V['Сколько граммов весит каждый из семи грузиков? Подпиши веса на рисунке.'] = fig(
    svg(sh(), vb=VB, label='Подвеска: семь пустых грузиков в три ряда', mw=380), '')
V['Значит: каждый из семи весов равен x, умноженному на целое число, и дробей нет.'] = fig(
    svg(sh(labels=LB, hi=('l',), fill={'l': GOLD}, over=''.join(rost(*e) for e in ST)), vb=VB,
        label='Веса через x: 2x; x, 6x; 3x, 4x, 18x, 24x', mw=440), 'Стрелка ведёт к более тяжёлому грузику.')
V['Заметим: правая ветвь начинается с 6x, левая с x, а нижние грузики в обеих ветвях втрое и в 4 раза тяжелее грузика среднего ряда своей ветви ⇒ каждый вес правой ветви в 6 раз больше веса на том же месте левой ⇒ S_{прав} в 6 раз больше S_{лев}.'] = fig(
    svg(sh(labels=LB, loops=[(('ll', 'l', 'lr'), BLUE), (('rl', 'r', 'rr'), GREEN)]), vb=VB,
        label='Левая ветвь x, 3x, 4x и правая ветвь 6x, 18x, 24x', mw=400), 'Левая и правая ветви.')
V['Другого заполнения нет: сумма всех семи весов задаёт x однозначно.'] = fig(
    svg(sh(nums=OT), vb=VB, label='Ответ: 26; 13, 78; 39, 52, 234, 312', mw=400), 'Веса грузиков в граммах.')
save(V, 'T4_glava_06')

# проверки: ключи и расстояния
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'glavy', 'glava_06.md')
par = [re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', x)).strip() for x in open(p).read().split('\n')]
for key in V:
    assert sum(key in x for x in par) == 1, key
names = list(PT)
for i, a in enumerate(names):
    for q in names[i + 1:]:
        assert math.dist(PT[a], PT[q]) >= 2 * R + 4, (a, q)
for a, q, k in ST:                                     # подпись множителя не касается грузиков
    m = re.findall(r"<text x='([-\d.]+)' y='([-\d.]+)'", rost(a, q, k))[0]
    assert min(math.dist((float(m[0]), float(m[1]) - 1.8), c) for c in PT.values()) >= R + 3, (a, q)
