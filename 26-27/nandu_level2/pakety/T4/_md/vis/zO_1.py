from ris import *
import re
# пятиугольная рамка: углы v1…v5 по часовой стрелке от верхнего, m_i — середина стороны v_i v_(i+1)
R, RAD = 7, 38
V5 = [(RAD * math.sin(2 * math.pi * i / 5), -RAD * math.cos(2 * math.pi * i / 5)) for i in range(5)]
PT = {f'v{i + 1}': p for i, p in enumerate(V5)}
for i in range(5):
    (x1, y1), (x2, y2) = V5[i], V5[(i + 1) % 5]
    PT[f'm{i + 1}'] = ((x1 + x2) / 2, (y1 + y2) / 2)
ED = [e for i in range(1, 6) for e in ((f'v{i}', f'm{i}'), (f'm{i}', f'v{i % 5 + 1}'))]

V = {}
V['Сколькими способами Абриль может разложить десять шаров? Объясни, как ты их считал.'] = fig(
    svg(schema(PT, ED, R=R), PT, label='Пятиугольная рамка: десять пустых лунок, пять в углах и пять на серединах сторон', mw=300, R=R),
    'Рамка.')

V['Назовём углы v₁, …, v₅, середины сторон m₁, …, m₅.'] = fig(
    svg(schema(PT, ED, R=R, labels={p: p[0] + '₁₂₃₄₅'[int(p[1]) - 1] for p in PT},
               loops=[(('v5', 'm5', 'v1'), BLUE), (('v1', 'm1', 'v2'), GREEN)], hi=('v1',)),
        PT, label='Первая и пятая стороны сходятся в верхнем углу v₁', mw=340, R=R, pad=6),
    'Начнём с верхнего угла. Его номер встретится и в первой сумме, и в последней.')

P = list(PT.values())
dmin = min(math.dist(p, q) for i, p in enumerate(P) for q in P[:i])
assert len(P) == 10 and len(ED) == 10 and dmin >= 2 * R + 4, dmin
md = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T4-O.md')).read()
par = [re.sub(r'\s+', ' ', re.sub(r'[*`]', '', b)).strip() for b in re.split(r'\n\s*\n', md)
       if not b.lstrip().startswith(('#', '|', '-', '>', '```', ':::'))]
for k in V:
    assert sum(k in b for b in par) == 1, k
print('мин. расстояние', round(dmin, 1), '| ключи найдены')
save(V, 'T4-O-1')
