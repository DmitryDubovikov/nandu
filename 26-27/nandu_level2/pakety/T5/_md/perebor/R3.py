# Три стопки, в каждой нечётное число тетрадей, всего 40?
строки = {b: [1 + b + t for t in (1, 3, 5, 7)] for b in (1, 3, 5)}
print("список (1-я стопка 1):", строки)
assert строки == {1: [3, 5, 7, 9], 3: [5, 7, 9, 11], 5: [7, 9, 11, 13]}
assert all(s % 2 for r in строки.values() for s in r)
все = [(f, s, t) for f in range(1, 41, 2) for s in range(1, 41, 2) for t in range(1, 41, 2)]
print("троек проверено:", len(все), "| с суммой 40:", sum(sum(x) == 40 for x in все),
      "| с чётной суммой:", sum(sum(x) % 2 == 0 for x in все))
assert not any(sum(x) % 2 == 0 for x in все)
