from ris import *
import re
# три качели-балансира в ряд: сиденья — пустые кружки над доской, под доской опора
R, H, D = 7, 14, 56      # радиус сиденья, полудлина до центра сиденья, шаг качелей
C = {'l': 0, 'm': D, 'r': 2 * D}
NAME = {'l': 'левая', 'm': 'средняя', 'r': 'правая'}
PT = {}
under = ''
for k, x in C.items():
    PT[k + '1'], PT[k + '2'] = (x - H, 0), (x + H, 0)
    under += f"<line x1='{x - H - R}' y1='{R + 1}' x2='{x + H + R}' y2='{R + 1}' stroke='{INK}' stroke-width='1.6' stroke-linecap='round'/>"
    under += poly([(x, R + 2), (x - 6, R + 13), (x + 6, R + 13)], INK, 0.7, 0.15)
    under += txt(x, R + 20, NAME[k], MUT, 4.6, '400')
VB = (-H - R - 5, -R - 4, 2 * D + 2 * (H + R + 5), 2 * R + 28)

V = {}
V['Сколькими способами Дельфина может рассадить шестерых детей? Объясни, как ты их считал.'] = fig(
    svg(schema(PT, under=under, R=R), label='Три качели-балансира в ряд, на каждой два пустых сиденья', mw=460, vb=VB),
    'Качели на площадке.')

P = list(PT.values())
dmin = min(math.dist(p, q) for i, p in enumerate(P) for q in P[:i])
assert len(P) == 6 and dmin >= 2 * R + 4, dmin
assert VB[0] + VB[2] >= max(p[0] for p in P) + R + 4 and VB[1] + VB[3] >= R + 22
md = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'glavy', 'T4-O-7.md')).read()
par = [re.sub(r'\s+', ' ', re.sub(r'[*`]', '', b)).strip() for b in re.split(r'\n\s*\n', md)
       if not b.lstrip().startswith(('#', '|', '-', '>', '```', ':::'))]
for k in V:
    assert sum(k in b for b in par) == 1, k
print('мин. расстояние', round(dmin, 1), '| ключи найдены')
save(V, 'T4-O-7')
