# E12: 12 карточек с числами 1–12 раздали двум игрокам; сумма Сони в 5 раз больше суммы Тимура. Сколько наборов у Сони?
from collections import Counter
from itertools import permutations
ALL = set(range(1, 13))
tim = []
for m in range(1 << 12):                       # все способы раздать 12 карточек
    t = [i + 1 for i in range(12) if m >> i & 1]
    if sum(ALL - set(t)) == 5 * sum(t):
        tim.append(t)
tim.sort(key=lambda t: (len(t), t))
print('ОТВЕТ N =', len(tim), ' разных наборов Сони:', len({tuple(sorted(ALL - set(t))) for t in tim}))
print('суммы (Тимур, Соня):', {(sum(t), sum(ALL - set(t))) for t in tim})
print('по числу карточек Тимура:', dict(Counter(len(t) for t in tim)))
print('по (числу карточек, x1):', dict(Counter((len(t), t[0]) for t in tim)))
for t in tim: print('  ', t, '| Соня', sorted(ALL - set(t)))
# ловушки
print('без набора из четырёх:', sum(len(t) < 4 for t in tim))
print('Тимур + Соня сложены:', 2 * len(tim))
print('порядок карточек Тимура важен:', sum(1 for n in range(1, 5) for p in permutations(ALL, n) if sum(p) == 13))
