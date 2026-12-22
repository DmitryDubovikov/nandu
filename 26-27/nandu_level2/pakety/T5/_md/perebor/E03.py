"""Т5, глава 3: карточки 1, 3, 4, 5, 6, 8 — две стопки с равными суммами, лишние карточки можно не брать."""
import os
import re
import sys
from itertools import product

CARDS = (1, 3, 4, 5, 6, 8)

# каждая карточка: 0 — лишняя, 1 — первая стопка, 2 — вторая стопка
found = {}
for places in product((0, 1, 2), repeat=len(CARDS)):
    first = tuple(n for n, p in zip(CARDS, places) if p == 1)
    second = tuple(n for n, p in zip(CARDS, places) if p == 2)
    extra = tuple(n for n, p in zip(CARDS, places) if p == 0)
    if first and second and sum(first) == sum(second):
        found.setdefault(sum(first), []).append((first, second, extra))

print("сумма всех карточек:", sum(CARDS))
print("а) возможные x:", sorted(found), "— всего", len(found))
for x in sorted(found):
    print(f"  x = {x}:", [r for r in found[x] if r[0] > r[1]])
assert sorted(found) == [4, 5, 6, 7, 8, 9, 11, 12, 13]

# таблицы решения: каждая строка есть среди найденных раскладок
TABLE = {
    4: ((4,), (1, 3)), 5: ((5,), (1, 4)), 6: ((6,), (1, 5)),
    7: ((1, 6), (3, 4)), 8: ((8,), (3, 5)), 9: ((1, 8), (3, 6)),
    11: ((3, 8), (5, 6)), 12: ((4, 8), (1, 5, 6)), 13: ((5, 8), (3, 4, 6)),
}
for x, (first, second) in TABLE.items():
    assert any(r[:2] == (first, second) for r in found[x]), x
    start = max(n for n in CARDS if n <= x)
    assert start in first, x  # первая стопка начата с самой большой карточки, не больше x
assert sorted(TABLE) == sorted(found)
print("б) все строки таблицы стопок верны")

# таблица «Идеи»: в первой стопке одна карточка 1, 3, 4, 5
for n in (1, 3, 4, 5):
    print(f"  первая стопка ({n}): вторая —", [r[1] for r in found.get(n, []) if r[0] == (n,)])

# промежуточные операнды
print("при x = 13 лишние:", {r[2] for r in found[13]})
assert {r[2] for r in found[13]} == {(1,)}
assert sum(CARDS) - 2 * 13 == 1 and sum(CARDS) - 2 * 10 == 7

# ловушки
print("взяты все карточки:", [x for x in found if any(not r[2] for r in found[x])])
print("все x от 4 до 13:", len(range(4, 14)))
print("в одной стопке одна карточка:", sorted(x for x in found if any(len(r[0]) == 1 for r in found[x])))

# сверка итоговой таблицы с текстом главы: python3 E03.py <глава.md>
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    text = open(sys.argv[1], encoding="utf-8").read()
    rows = re.findall(r"^\| (\d+) \| ([\d, ]+) \| ([\d, ]+) \|$", text, re.M)
    got = {int(x): (tuple(map(int, f.split(", "))), tuple(map(int, s.split(", ")))) for x, f, s in rows}
    assert got == TABLE, got
    print("таблица ответа в тексте совпала, строк:", len(got))
