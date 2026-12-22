# R5: возрасты Ани < Бруно < Веры, целые от 1, сумма 15; группы по возрасту Ани.
r = [(a, b, v) for a in range(1, 16) for b in range(a + 1, 16) for v in range(b + 1, 16) if a + b + v == 15]
SPISOK = {1: [(2, 12), (3, 11), (4, 10), (5, 9), (6, 8)], 2: [(3, 10), (4, 9), (5, 8), (6, 7)],
          3: [(4, 8), (5, 7)], 4: [(5, 6)]}
for a in range(1, 16): assert [t[1:] for t in r if t[0] == a] == SPISOK.get(a, []), a
print("N =", len(r), "группы", [len(x) for x in SPISOK.values()]); assert len(r) == 12
