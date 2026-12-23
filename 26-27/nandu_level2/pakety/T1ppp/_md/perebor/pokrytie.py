"""Таблица «приём → боевые задачи» учебника Т1‴ и её проверка.

python3 26-27/nandu_level2/pakety/T1ppp/_md/perebor/pokrytie.py
Проверяет по _md/priemy.md: каждая из 7 задач шапки стоит хотя бы у одного приёма; лишних задач нет;
число в «Боевые задачи (N)» равно длине списка; если глава уже написана в T1ppp_stranica.md — её крючок,
правило и строка «Боевые задачи» совпадают с priemy.md буква в букву.
"""
import os, re
D = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(D, '..', '..', 'T1ppp_stranica.md')).read()
pr = open(os.path.join(D, '..', 'priemy.md')).read().split('## Не главы')[0]
head = re.search(r'\*\*Боевые задачи \((\d+)\):\*\* (.+?)</small>', src)
ALL = [re.match(r'(инт|зон|пров|рег|нац) \d{4}(?: I{1,2})? №\d', z.strip()).group(0) for z in head.group(2).split(' · ')]
assert len(ALL) == int(head.group(1)) == len(set(ALL)) == 7
seen = set()
chap = re.findall(r'(?m)^### (\d+)\. (.+?)\n\n((?:.+\n)+?)\n(?:<small>(?!\*\*Боевые).*</small>\n\n)*<small>\*\*Боевые задачи \((\d+)\):\*\* (.+?)</small>', pr)
assert len(chap) == 10, len(chap)
for n, hook, rule, cnt, tasks in chap:
    hook = re.sub(r' ⟲ \(.+?\)$', '', hook)
    ts = tasks.split(' · ')
    assert len(ts) == int(cnt), (n, ts)
    for t in ts:
        assert t in ALL, (n, t)
    seen |= set(ts)
    print(f'{n:>2}. ({cnt}) {hook}')
    m = re.search(r'(?m)^## %s\. (.+)$' % n, src)
    if m:
        assert m.group(1) == hook, f'глава {n}: крючок в учебнике «{m.group(1)}»'
        body = src[m.end():m.end() + 3000]
        assert body.lstrip('\n').startswith(rule.strip()), f'глава {n}: правило расходится с priemy.md'
        assert f'<small>**Боевые задачи ({cnt}):** {tasks}</small>' in body, f'глава {n}: строка «Боевые задачи»'
        assert f':::priem {re.sub(r" [(]новый[)]$", "", hook)}' in src, f'глава {n}: нет рамки с крючком'
assert seen == set(ALL), set(ALL) - seen
print('каждая из 7 задач шапки стоит хотя бы в одной главе ✓')
