# E04: трёхзначные чётные числа, в которых 8 встречается ровно один раз
A = [n for n in range(100, 1000) if n % 2 == 0 and str(n).count("8") == 1]
print("ответ", len(A))
for i in range(3):
    W = [n for n in A if str(n)[i] == "8"]
    print("8 на месте", i + 1, ":", len(W), "начало", W[:10])
    for j in range(3):
        d = sorted({str(n)[j] for n in W})
        print("   место", j + 1, "цифры", " ".join(d), "всего", len(d))
W1 = [n for n in A if str(n)[0] == "8"]
print("группы мира 1 по второй цифре:", {d: [n for n in W1 if str(n)[1] == d] for d in "012345679"})
# ловушки
print("0 разрешён на месте 1:", sum(1 for n in range(0, 1000, 2) if f"{n:03d}".count("8") == 1))
print("все миры как первый:", 3 * len(W1))
print("хотя бы одна 8:", sum(1 for n in range(100, 1000, 2) if "8" in str(n)))
