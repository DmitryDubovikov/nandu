# E06: программа концерта из шести номеров — вальс, танго (танцы), «Лето», «Дождь» (песни), фокус, стихотворение.
# Оба танца подряд, обе песни подряд. Перебор всех 720 порядков шести номеров прямо по условию.
from itertools import permutations
from collections import Counter

NOMERA = ["вальс", "танго", "Лето", "Дождь", "фокус", "стихотворение"]
TANCY, PESNI = {"вальс", "танго"}, {"Лето", "Дождь"}

def podryad(p, para):
    i, j = sorted(p.index(x) for x in para)
    return j - i == 1

def vid(x):
    return "танцы" if x in TANCY else "песни" if x in PESNI else x

def blocks(p):
    out = []
    for x in p:
        if not out or out[-1] != vid(x) or vid(x) in ("фокус", "стихотворение"):
            out.append(vid(x))
    return tuple(out)

def count(tancy=True, pesni=True):
    return sum(1 for p in permutations(NOMERA)
               if (not tancy or podryad(p, TANCY)) and (not pesni or podryad(p, PESNI)))

good = [p for p in permutations(NOMERA) if podryad(p, TANCY) and podryad(p, PESNI)]
print("ответ N(программ):", len(good))

# группы списка в рамке: порядок блоков -> сколько программ
gr = Counter(blocks(p) for p in good)
print("порядков блоков:", len(gr), "| длины групп:", set(gr.values()))
first = ("танцы", "песни", "фокус", "стихотворение")
print("первая группа (порядок блоков танцы, песни, фокус, стихотворение):")
for p in good:
    if blocks(p) == first:
        print("   ", p)

# список раздела 1: порядки блоков по первому блоку
by_first = Counter(b[0] for b in gr)
print("порядки блоков по первому блоку:", dict(by_first))
print("первая группа порядков блоков:", sorted(b for b in gr if b[0] == "танцы"))

# раздел 2: порядки внутри блоков
print("N(порядков в блоке танцев):", len({tuple(x for x in p if x in TANCY) for p in good}))
print("N(порядков в блоке песен):", len({tuple(x for x in p if x in PESNI) for p in good}))

# ловушки
print("ловушка: без порядка внутри блоков (программы с точностью до порядка внутри):",
      len({tuple(vid(x) for x in p) for p in good}))
print("ловушка: порядок внутри только у танцев:",
      len({tuple(x if x in TANCY else vid(x) for x in p) for p in good}))
# ловушка 3: порядков двух блоков (танцы, песни) без фокуса и стихотворения, с порядками внутри
two = {tuple(x for x in p if x in TANCY | PESNI) for p in good}
print("ловушка: в ряд встают только два блока, фокус и стихотворение забыты:", len(two))
print("контроль: без условий", count(False, False), "| только танцы подряд", count(True, False))
