"""Т5, глава 2: три грядки с тюльпанами, всего 75; с одной пересадили на две другие, стало поровну.
Нечётность дана только двум грядкам, на которые пересаживали (n2 и n3)."""
T = 75

# полный перебор начальных чисел и пересадок; ни 25, ни чётность n1 заранее не используются
def vozmozhnosti(nechet=True, raznye=True, kopali=(15, 16, 17), pervaya=None):
    res = set()
    for n1 in range(1, T - 1):
        if pervaya is not None and n1 % 2 != pervaya:
            continue
        for n2 in range(1, T - n1):
            n3 = T - n1 - n2
            if nechet and not (n2 % 2 and n3 % 2):
                continue
            if raznye and len({n1, n2, n3}) < 3:
                continue
            for m in kopali:
                for p2 in range(1, m):
                    p3 = m - p2
                    if n1 - m == n2 + p2 == n3 + p3:
                        # порядок грядок не важен: тройка по убыванию
                        res.add(tuple(sorted((n1, n2, n3), reverse=True)))
    return sorted(res, reverse=True)

otvet = vozmozhnosti()
print("ответ:", otvet)
assert otvet == [(41, 23, 11), (41, 21, 13), (41, 19, 15)]
print("стало на каждой:", T // 3, "остаток", T % 3)
for m in (15, 16, 17):
    print("выкопали", m, "| грядка 1:", T // 3 + m, "| возможностей:", len(vozmozhnosti(kopali=(m,))),
          "| без нечётности:", len(vozmozhnosti(nechet=False, kopali=(m,))))
print("грядки 2 и 3 вместе:", T - 41, "| наименьшее на грядке 2:", T - 41 - 23)
print("таблица:", [(n, 34 - n, "да" if n < 34 - n else "нет") for n in range(11, 18, 2)])
print("пересадки:", [(n1 - 25, 25 - n2, 25 - n3) for n1, n3, n2 in otvet])
print("ловушка «без нечётности»:", len(vozmozhnosti(nechet=False)))
print("ловушка «на грядке 1 чётное»:", vozmozhnosti(pervaya=0))
print("ловушка «не разные»:", [v for v in vozmozhnosti(raznye=False) if v not in otvet])
print("врезка:", 8 + 6, 8 - 6, 9 + 5, 9 - 5, 9 + 6, 9 - 6, 3 + 5 + 4, 3 + 5 + 7 + 4)
