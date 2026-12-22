A = [str(n) for n in range(100, 1000) if n % 2 == 0 and len(set(str(n))) == 3]
print("N =", len(A))
for z in "02468":
    w = [s for s in A if s[2] == z]
    print("последняя", z, len(w), "группы:", {f: sum(s[0] == f for s in w) for f in "123456789"})
print("последняя 0, первая 1 и 2:", [s for s in A if s[2] == "0" and s[0] in "12"])
print("последняя 2, первая 1 и 3:", [s for s in A if s[2] == "2" and s[0] in "13"])
B = [f"{n:03d}" for n in range(0, 1000, 2)]
print("ловушка 1 (0 на первом месте):", sum(len(set(s)) == 3 for s in B))
print("ловушка 2 (последняя не 0):", sum(s[2] != "0" for s in A))
print("ловушка 3 (0 на втором месте запрещён):", sum(s[1] != "0" for s in A))
