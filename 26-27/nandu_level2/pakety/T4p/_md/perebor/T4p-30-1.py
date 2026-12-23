"""T4p-30-1, ночи смотрителя маяка: все 70 ночей строятся ночь за ночью по закону условия, ответы читаются из ряда."""
import os, re

nochi = [None]                                   # nochi[n] — занятие в ночь n
zanyatie, skolko = 'дежурит', 1
ostalos = skolko
while len(nochi) <= 70:
    nochi.append(zanyatie)
    ostalos -= 1
    if ostalos == 0:
        zanyatie = 'отдыхает' if zanyatie == 'дежурит' else 'дежурит'
        skolko += 1
        ostalos = skolko
assert len(nochi) == 71
assert nochi[1:16] == ['дежурит'] + ['отдыхает'] * 2 + ['дежурит'] * 3 + ['отдыхает'] * 4 + ['дежурит'] * 5

dezh = [n for n in range(1, 71) if nochi[n] == 'дежурит']
assert nochi[70] == 'отдыхает'
assert dezh[-1] == 66
assert len(dezh) == 36 == 1 + 3 + 5 + 7 + 9 + 11

# куски, прочитанные из построенного ряда
kuski, a = [], 1
for n in range(2, 72):
    if n == 71 or nochi[n] != nochi[a]:
        kuski.append((nochi[a], a, n - 1))
        a = n
assert len(kuski) == 12 and kuski[11] == ('отдыхает', 67, 70) and kuski[10] == ('дежурит', 56, 66)

# таблица решения: каждая строка сверяется с рядом (кусок 12 обрезан ночью 70, целиком кончился бы ночью 78)
md = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T4p-30.md')).read()
md = md.split('## T4p-30-1 ')[1].split('\n## ')[0]
stroki = re.findall(r'(?m)^\| (\d+) \| (\d+) \| (.+?) \|$', md)
assert len(stroki) == 12
pred = 0
for (k, dl, f), (z, p, q) in zip(stroki, kuski):
    k, dl, kon = int(k), int(dl), int(f.split('=')[-1])
    assert dl == k and p == pred + 1
    assert kon == (q if k < 12 else 78) and (k == 12 or q - p + 1 == dl)
    assert k == 1 or f == f'{pred} + {dl} = {kon}'
    assert (k % 2 == 1) == (z == 'дежурит')
    pred = kon
assert [int(s[0]) for s in stroki] == list(range(1, 13))

assert divmod(12, 2) == (6, 0) and divmod(11, 2) == (5, 1)
assert 70 - (2 + 4 + 6 + 8 + 10 + 12) == 28           # ловушка в)
print('OK: ночь 70', nochi[70], '· последняя ночь дежурства', dezh[-1], '· ночей дежурства', len(dezh))
