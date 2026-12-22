# E19: дома 3, 7, 11, …, 99 (шаг 4); приглашения занесли в несколько разных домов, сумма номеров 94. Сколько наборов домов?
from collections import Counter
from functools import lru_cache
D = list(range(3, 100, 4))

def sets(total, start=0, step=1):
    """Все наборы домов по возрастанию с данной суммой; step = 0 разрешает повтор дома."""
    if total == 0: yield ()
    for i in range(start, len(D)):
        if D[i] > total: break
        for r in sets(total - D[i], i + step, step): yield (D[i],) + r

res = sorted(sets(94), key=lambda s: (len(s), s))
print('домов на улице:', len(D), ' ОТВЕТ N =', len(res))
print('по числу домов:', dict(Counter(map(len, res))))
for s in res: print('  ', s, 'шаги', [(h - 3) // 4 for h in s], 'сумма шагов', sum((h - 3) // 4 for h in s))
print('наименьшие суммы:', [(n, sum(D[:n])) for n in range(1, 9)])
print('n, 94 − 3n:', [(n, 94 - 3 * n, (94 - 3 * n) % 4 == 0) for n in range(1, 7)])
# ловушки
print('забыть дом 3:', sum(3 not in s for s in res))
print('только два дома:', sum(len(s) == 2 for s in res))
print('два дома, дом можно взять дважды:', sum(len(s) == 2 for s in sets(94, 0, 0)), '⇒ всего', sum(len(s) == 2 for s in sets(94, 0, 0)) + sum(len(s) == 6 for s in res))
