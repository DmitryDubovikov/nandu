"""Условия на опознание T1ppp-O-6 … T1ppp-O-9: полный перебор по условию и сверка таблиц и первых формул."""


def o6():
    """Танцпол: синие плитки считаются прямо по сетке, без формулы периметра."""
    res = []
    for w in range(1, 361):
        for l in range(w + 1, 361):
            if l * w != 360:
                continue
            blue = sum(1 for i in range(l) for j in range(w)
                       if i in (0, l - 1) or j in (0, w - 1))
            if w <= 2:
                assert blue == 360          # при ширине 1 и 2 жёлтых нет
            if blue < 360 and blue % 8 == 0 and blue // 8 <= 12:
                res.append((l, w, blue // 8))
    pairs = [(360 // w, w) for w in range(3, 19) if 360 % w == 0]
    assert pairs[:4] == [(120, 3), (90, 4), (72, 5), (60, 6)] and 360 % 7
    assert 18 * 18 < 360 < 19 * 19
    assert sorted((l, w) for l, w, _ in res) == sorted(
        (l, w) for l, w in pairs
        if (2 * l + 2 * w - 4) % 8 == 0 and 2 * l + 2 * w - 4 <= 96)
    return "(длина, ширина, коробок)", res


def o7():
    """Фейерверк."""
    res = [(a, b, c) for a in range(5, 201) for b in range(4, 201) for c in range(4, 201)
           if 8 * a + 11 * b + 15 * c == 200]
    assert [84 + 15 * c for c in range(4, 9)] == [144, 159, 174, 189, 204]
    bound = (200 - 8 * 5 - 11 * 4) // 15
    assert bound == 7 and max(c for *_, c in res) <= bound   # а) 8 долгих — нет
    return "(коротких, средних, долгих)", res


def o8():
    """Прыжки кенгуру."""
    res = [(a, b, c) for a in range(1, 96) for b in range(1, 96) for c in range(1, 96)
           if 2 * a + 5 * b + 7 * c == 95
           and a % 2 == 0 and a <= 14 and 4 <= b <= 14 and c % 3 == 0 and c <= 10]
    v2 = [a for a in range(1, 96) if a % 2 == 0 and a <= 14]
    v5 = [b for b in range(1, 96) if 4 <= b <= 14]
    v7 = [c for c in range(1, 96) if c % 3 == 0 and c <= 10]
    assert (len(v2), len(v5), v7) == (7, 11, [3, 6, 9])
    assert {c for *_, c in res} == {3, 6, 9}                  # ни один мир не пуст
    return "(прыжков на 2, на 5, на 7 м)", res


def o9():
    """Мячи."""
    res = [(a, b, c) for a in range(1, 101) for b in range(1, 101) for c in range(1, 101)
           if 9 * a + 15 * b + 4 * c == 100 and 4 * c < 9 * a + 15 * b]
    can = [any(9 * a + 15 * b == 100 - 4 * c for a in range(1, 12) for b in range(1, 8))
           for c in range(1, 6)]
    assert can == [True, False, False, True, False]
    assert 9 * 4 + 15 * 4 == 96 and 9 * 1 + 15 * 5 == 84
    assert all(4 * c % 3 == 100 % 3 for *_, c in res)
    assert 9 not in {c for *_, c in res}                      # а) 9 тубусов — нет
    return "(коробок по 9, коробок по 15, тубусов)", res


for name, f in (("O-6", o6), ("O-7", o7), ("O-8", o8), ("O-9", o9)):
    head, res = f()
    assert res
    print(f"T1ppp-{name} {head}: {len(res)} — {res}")
print("Все проверки прошли")
