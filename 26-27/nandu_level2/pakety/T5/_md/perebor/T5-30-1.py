"""T5-30-1: маляр и колесо обозрения. Прямая имитация всех переходов, по одной кабинке."""
KABINOK, SHAG, PEREHODOV = 156, 28, 300

pokrashena = [False] * (KABINOK + 1)
mesto = 1
pokrashena[mesto] = True
ostanovki = [mesto]
for _ in range(PEREHODOV):
    for _ in range(SHAG):                      # идём по одной кабинке, без остатков
        mesto = 1 if mesto == KABINOK else mesto + 1
    pokrashena[mesto] = True
    ostanovki.append(mesto)

n = sum(pokrashena)
print("остановок", len(ostanovki), "| покрашено", n)
print("ОТВЕТ: не покрашено", KABINOK - n)
print("первые остановки:", ostanovki[:10])

videl = set()
for povtor, k in enumerate(ostanovki):
    if k in videl:
        break
    videl.add(k)
print("первый повтор: после перехода", povtor, "у кабинки", ostanovki[povtor])
print("кругов до повтора:", SHAG * povtor / KABINOK, "| кабинок пройдено", SHAG * povtor)

# делимости из раздела 1.1: наименьший x у каждой записи
for m, d in ((28, 156), (14, 78), (7, 39)):
    print(f"{m} * x делится на {d}: x =", [x for x in range(1, 200) if m * x % d == 0][:3])

krug1 = [k for k in range(1, KABINOK + 1, SHAG)]
print("ловушка «все покрашены»:", 0)
print("ловушка «каждый круг как первый»:", krug1, KABINOK - len(krug1))
print("ловушка «x делится на 78»:", KABINOK - 78)
