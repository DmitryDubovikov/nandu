"""Т5, глава 9: робот и фонари. Прямая имитация всех переходов, по одному фонарю."""
FONAREY, SHAG, PEREHODOV = 54, 24, 100

gorit = [False] * (FONAREY + 1)
mesto = 1
gorit[mesto] = True
stoyanki = [mesto]
for _ in range(PEREHODOV):
    for _ in range(SHAG):                      # идём по одному фонарю, без остатков
        mesto = 1 if mesto == FONAREY else mesto + 1
    gorit[mesto] = True
    stoyanki.append(mesto)

zazhglis = [f for f in range(1, FONAREY + 1) if gorit[f]]
print("стоянок", len(stoyanki), "| зажглись", len(zazhglis), zazhglis)
print("ОТВЕТ: не загорелись", FONAREY - len(zazhglis))

povtor = next(i for i in range(len(stoyanki)) if stoyanki[i] in stoyanki[:i])
print("первый повтор: после перехода", povtor, "у фонаря", stoyanki[povtor])
print("таблица:", list(enumerate(stoyanki[:povtor + 1])))
print("дальше по тому же кругу:", all(stoyanki[i] == stoyanki[i - povtor] for i in range(povtor, len(stoyanki))))

krug1 = [1]
while krug1[-1] + SHAG <= FONAREY:
    krug1.append(krug1[-1] + SHAG)
print("ловушка «все горят»:", 0)
print("ловушка «каждый круг как первый»:", krug1, FONAREY - len(krug1))
print("ловушка «фонарь 1 дважды»:", FONAREY - len(stoyanki[:povtor + 1]))

# сверка с текстом главы: строки таблицы
import re, sys
if len(sys.argv) > 1:
    t = open(sys.argv[1], encoding="utf-8").read()
    stroki = [int(m) for m in re.findall(r"^\| (?:начало|\d+) \| (\d+) \|", t, re.M)]
    print("таблица в тексте совпала:", stroki == stoyanki[:povtor + 1])
