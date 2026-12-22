# T3-O-6: шесть лошадей (Г, З, В, Л, П, С) в стойлах 1–6 в ряд.
# Гром в стойле 2 или 5; Зорька и Ветерок в соседних стойлах.
# Перебор «в лоб»: все 720 расстановок, отбор по условиям.
from itertools import permutations

H = 'ГЗВЛПС'
def ok(p):
    return p.index('Г') + 1 in (2, 5) and abs(p.index('З') - p.index('В')) == 1

good = [p for p in permutations(H) if ok(p)]
print('ответ N =', len(good))
assert len(good) == 72

w2 = [p for p in good if p.index('Г') == 1]
w5 = [p for p in good if p.index('Г') == 4]
print('N(Гром в стойле 2) =', len(w2), 'N(Гром в стойле 5) =', len(w5))
assert len(w2) == len(w5) == 36 and len(w2) + len(w5) == len(good)

# Отражение (чтение справа налево) — взаимно однозначное соответствие миров
ref = lambda p: tuple(reversed(p))
assert sorted(ref(p) for p in w2) == sorted(w5)
assert all(ok(ref(p)) for p in good)  # отражение не меняет условий

# Таблица «Выпиши по порядку»: Гром в 2, Зорька и Ветерок в 3 и 4 (З левее), остальные по алфавиту в стойлах 1, 5, 6
rows = sorted([p for p in w2 if p[2] == 'З' and p[3] == 'В'],
              key=lambda p: (sorted('ЛПС').index(p[0]), sorted('ЛПС').index(p[4])))
first4 = [''.join(p) for p in rows[:4]]
print('первые строки:', first4, 'отражения:', [''.join(ref(p)) for p in rows[:4]])
assert first4 == ['ЛГЗВПС', 'ЛГЗВСП', 'ПГЗВЛС', 'ПГЗВСЛ']
assert [''.join(ref(p)) for p in rows[:4]] == ['СПВЗГЛ', 'ПСВЗГЛ', 'СЛВЗГП', 'ЛСВЗГП']
assert all(ref(p) in w5 for p in rows)
print('OK')
