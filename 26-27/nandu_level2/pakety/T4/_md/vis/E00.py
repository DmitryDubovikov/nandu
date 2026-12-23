from ris import *
import re
V = {}
# 1. лесенка: ступеньки — столбики, число написано на ступеньке
LS = {i: (20 * i, -12 * i) for i in range(5)}
steps = ''.join(poly([(20*i-10, -12*i-10), (20*i+10, -12*i-10), (20*i+10, 14), (20*i-10, 14)], DIM, 0.8, 0.18) for i in range(5))
lb = (-15, -63, 110, 82)
V['Какие числа могут стоять на средней ступеньке?'] = fig(svg(schema(LS, under=steps), vb=lb, label='Лесенка из пяти ступенек', mw=320), 'Лесенка.')
def les(n): return schema(LS, under=steps, nums=dict(enumerate(n)), hi=(2,))
LEST = [(2, 5, 1, 3, 4), (1, 5, 3, 2, 4), (1, 4, 5, 2, 3)]
V['На средней ступеньке лесенки может стоять 1, 3 или 5.'] = fig(row([les(n) for n in LEST], LS, ['x = 1', 'x = 3', 'x = 5'], vb=lb, label='Три расстановки на лесенке'), 'По одной расстановке для каждого x.')
# 2. змей
ZM = {'t': (0, -22), 'l': (-18, 0), 'r': (18, 0), 'b': (0, 28)}
ZE = [('b', 'l'), ('l', 't'), ('t', 'r'), ('r', 'b')]
tail = "<path d='M0,35 q5,4 0,8 q-5,4 0,8' fill='none' stroke='%s' stroke-width='0.8'/>" % DIM
zb = (-32, -34, 64, 90)
V['Сколькими способами можно расставить числа на змее?'] = fig(svg(schema(ZM, ZE, under=tail), vb=zb, label='Воздушный змей с четырьмя углами', mw=210), 'Воздушный змей.')
side = txt(28, 2, 'b + l', MUT, 4.6, '400', 'start') + txt(10, -24, 'l + r', MUT, 4.6, '400', 'start')
V['Числа слева, снизу, справа и сверху обозначим l, b, r и t:'] = fig(svg(schema(ZM, ZE, under=tail, labels={k: k for k in ZM}, hi=('l',), over=side), vb=(-32, -34, 78, 90), label='Буквы на змее', mw=250), 'Число l входит в обе суммы.')
# 3. брелок
BR = {'l': (-28, 0), 'x': (0, 0), 't': (24, -13.86), 'b': (24, 13.86)}
rings = ring(-14, 0, 14) + ring(16, 0, 16)
V['Сколькими способами можно написать числа на бусинах брелока?'] = fig(svg(schema(BR, under=rings), BR, label='Брелок из двух колец с четырьмя бусинами', mw=300, pad=6), 'Брелок.')
V['число на общей бусине обозначим x, на левой l, на правой верхней t, на правой нижней b.'] = fig(svg(schema(BR, under=rings, labels={k: k for k in BR}, hi=('x',)), BR, label='Буквы на бусинах', mw=300, pad=6), 'Бусина x входит в оба кольца.')
# 4. окно
OK = {'tl': (0, 0), 'tr': (20, 0), 'bl': (0, 20), 'br': (20, 20)}
frame = (f"<rect x='-11' y='-11' width='42' height='42' rx='1.5' fill='none' stroke='{DIM}' stroke-width='1.6'/>"
         f"<path d='M10,-11 V31 M-11,10 H31' stroke='{DIM}' stroke-width='1.6'/>")
V['Сколькими способами можно расклеить числа на окне?'] = fig(svg(schema(OK, sq=tuple(OK), under=frame), OK, label='Окно с четырьмя стёклами', mw=200, pad=7), 'Окно.')
MIR = [(1, 6), (2, 3), (3, 2), (6, 1)]
V['N = N(1, 6) + N(2, 3) + N(3, 2) + N(6, 1) = 4 + 2 + 2 + 4 = 12'] = fig(row([schema(OK, sq=tuple(OK), under=frame, nums={'tl': p, 'tr': q}) for p, q in MIR], OK, [f'N({p}, {q})' for p, q in MIR], pad=7, label='Четыре мира окна', mw=620), 'Четыре мира: в скобках верхние числа (слева, справа).')
# 5. бабочка
BA = {'l': (-23, 0), 'm': (0, 0), 'r': (23, 0)}
def wing(s):
    return (f"<path d='M{s*3},-3 C{s*8},-26 {s*36},-26 {s*36},-6 C{s*36},2 {s*33},4 {s*30},6 C{s*36},20 {s*12},24 {s*3},4 Z' "
            f"fill='{DIM}' fill-opacity='0.22' stroke='{DIM}' stroke-width='0.8'/>")
wings = wing(-1) + wing(1) + f"<path d='M-2,-7 Q-4,-15 -8,-18 M2,-7 Q4,-15 8,-18' fill='none' stroke='{DIM}' stroke-width='0.8'/>"
bb = (-40, -25, 80, 46)
V['Сколькими способами можно написать числа на бабочке?'] = fig(svg(schema(BA, under=wings), vb=bb, label='Бабочка: два крыла и тело', mw=300), 'Бабочка.')
V['Пар чисел для крыльев пять: 2 и 3, 2 и 4, 2 и 5, 2 и 6, 3 и 4.'] = fig(row([schema(BA, under=wings, nums=dict(l=p, m=6, r=q)) for p, q in ((2, 3), (3, 2))], BA, ['(2, 6, 3)', '(3, 6, 2)'], vb=bb, label='Обмен чисел на крыльях', mw=520), 'Пара 2 и 3: два порядка.')
save(V, 'T4_glava_00')

# проверки: ключи и расстояния
here = os.path.dirname(os.path.abspath(__file__))
md = open(os.path.join(here, '../glavy/glava_00.md')).read()
par = [' '.join(p.split()) for p in re.split(r'\n\s*\n', re.sub(r'```.*?```', '', md, flags=re.S))]
for k in V:
    hit = [p for p in par if k in p]
    assert len(hit) == 1 and hit[0][0] not in '|#<->' and md.count(k) == 1, (k, hit)
for P in (LS, ZM, BR, OK, BA):
    n = list(P)
    for i in range(len(n)):
        for j in range(i):
            assert math.dist(P[n[i]], P[n[j]]) >= 18, (n[i], n[j])
from xml.dom.minidom import parseString
for v in V.values(): parseString(v)
print('ключи, расстояния, SVG: OK')
