"""T1ppp-50-1 — тропинки от фонтана: полный перебор по условию, сверка с текстом задачи.

Запуск: python3 T1ppp-50-1.py [файл задачи .md]
"""
import re
import sys

KRASNYE = [[12], [6], [13], [18, 21], [16, 19]]  # красные числа на тропинках 1–5
VSE_KR = sum(map(sum, KRASNYE))
M = 300  # белое и каждое синее число: от 1 до M
VSEGO = 160


def perebor(ot=1, belyh=1):
    """Все (x, S, синие). x и синее 1 — любые от 1 (от ot) до M; прочие синие однозначно заданы равенством сумм.

    ot — наименьшее разрешённое синее число; belyh — сколько раз белый столбик входит в общую сумму.
    """
    res = []
    for x in range(1, M + 1):
        for s1 in range(ot, M + 1):
            s = x + 12 + s1
            sin = [s - (x if i < 3 else 0) - sum(g) for i, g in enumerate(KRASNYE)]
            if min(sin) < ot or max(sin) > M:
                continue
            if belyh * x + VSE_KR + sum(sin) == VSEGO:
                res.append((x, s, sin))
    return res


OTVET = [(20, 40, [8, 14, 7, 1, 5]), (25, 42, [5, 11, 4, 3, 7]), (30, 44, [2, 8, 1, 5, 9])]
vse = perebor()
for v in vse:
    print(v)
assert vse == OTVET
assert 1 + sum(map(len, KRASNYE)) + 5 == 13

# ход решения: границы и отсев
assert all(5 * s == 160 + 2 * x for x, s, _ in vse)
assert 160 - 2 * 14 == 132 and 132 // 3 == 44
assert [s for s in range(40, 45) if 5 * s % 2 == 0] == [40, 42, 44]
assert len({(5 * s - 160) // 2 for s in (40, 42, 44)}) == 3  # разным S отвечают разные x

# ловушки
assert perebor(belyh=3) == [] and 160 == 5 * 32 and 32 < 40   # белый трижды внутри 160 (5 · S = 160)
# положительность забыта на тропинках 1–3, а на 4 и 5 соблюдена
lish = [v for v in perebor(ot=-5) if v not in vse and min(v[2][3:]) >= 1]
assert [(x, s, b[2]) for x, s, b in lish] == [(35, 46, -2), (40, 48, -5)]
assert [(5 * s - 160) / 2 for s in (41, 43)] == [22.5, 27.5]

if len(sys.argv) > 1:
    t = open(sys.argv[1], encoding="utf-8").read()

    def ryady(nachalo):
        return [[int(n) for n in re.findall(r"\d+", r)]
                for r in re.findall(r"^\| " + nachalo + r"[^|]*\| (.*) \|$", t, re.M)]

    assert ryady("белый и красные") == [[x + 12, x + 6, x + 13, 39, 35] for x, _, _ in OTVET]
    assert ryady("синий = ") == [b for _, _, b in OTVET]
    otv = re.findall(r"^\| \d \| \*\*(\d+)\*\* \| ([\d, ]+) \| (\d+) \|$", t, re.M)
    assert [(int(x), int(s), list(map(int, b.split(", ")))) for x, b, s in otv] == OTVET
    assert re.search(r"^\| S \| 40 \| 41 \| 42 \| 43 \| 44 \|$", t, re.M)
    pyat = re.search(r"^\| 5 · S \| (.*) \|$", t, re.M).group(1)
    assert [int(n) for n in pyat.split(" | ")] == [5 * s for s in range(40, 45)]
    del2 = re.search(r"^\| 5 · S делится на 2\? \| (.*) \|$", t, re.M).group(1)
    assert del2.split(" | ") == ["нет" if 5 * s % 2 else "**да**" for s in range(40, 45)]
    print("таблицы в тексте сверены")
print("OK: возможностей", len(vse))
