# Перебор «в лоб» к главе 9 учебника Т3: расписание мастер-классов.
# Все тройки разных мастер-классов из семи (порядок важен), фильтр — не больше одного спортивного.
from itertools import permutations, combinations

CR = ["рисование", "лепка", "оригами", "вышивка"]
SP = ["футбол", "плавание", "теннис"]
ALL = CR + SP

def n_sport(s):
    return sum(1 for m in s if m in SP)

every = list(permutations(ALL, 3))
good = [s for s in every if n_sport(s) <= 1]

print("всех троек без условия:", len(every))
print("по числу спортивных (строки таблицы):",
      {k: sum(1 for s in every if n_sport(s) == k) for k in range(4)})

N0 = [s for s in good if n_sport(s) == 0]
N1 = [s for s in good if n_sport(s) == 1]
print("N(ни одного спортивного) =", len(N0))
print("  группы по первому занятию:", {f: sum(1 for s in N0 if s[0] == f) for f in CR})
print("N(один спортивный) =", len(N1))
print("  N(занятий для спортивного) =", len({next(i for i, m in enumerate(s) if m in SP) for s in N1}))
print("  N(спортивных мастер-классов) =", len({m for s in N1 for m in s if m in SP}))
# творческие на двух других занятиях при фиксированных занятии и спортивном
fixed = [s for s in N1 if s[0] == "футбол"]
print("  N(творческих на двух других занятиях) при футболе на первом =", len(fixed))
print("  группы по занятию спортивного:",
      {i + 1: sum(1 for s in N1 if s[i] in SP) for i in range(3)})
print("ОТВЕТ N =", len(good))

# ловушки
print("ловушка 1, «ровно один»:", len(N1))
print("ловушка 2, спортивный всегда на первом:", len(N0) + sum(1 for s in N1 if s[0] in SP))
unordered_pairs_world1 = len({(i, sp, frozenset(m for m in s if m in CR))
                              for s in N1
                              for i, sp in [(next(j for j, m in enumerate(s) if m in SP),
                                             next(m for m in s if m in SP))]})
print("ловушка 3, творческие без порядка в мире с одним спортивным:",
      len(N0) + unordered_pairs_world1, "(мир:", unordered_pairs_world1, ")")
# короткий путь «все минус плохие» для сравнения
print("все минус плохие:", len(every), "-", len(every) - len(good), "=", len(good))
