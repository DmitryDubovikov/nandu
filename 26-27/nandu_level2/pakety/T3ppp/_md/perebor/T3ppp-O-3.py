# T3ppp-O-3: соты: верхний ряд 6 ячеек, мёда столько же, сколько пыльцы; нижний 9, мёда на 3 больше
from itertools import product
A = B = N = 0
for t in product((0, 1), repeat=15):      # 1 это мёд; первые 6 ячеек это верхний ряд
    if sum(t[:6]) == 3 and sum(t[6:]) - (9 - sum(t[6:])) == 3:
        N += 1
A = sum(sum(t) == 3 for t in product((0, 1), repeat=6))
B = sum(2 * sum(t) - 9 == 3 for t in product((0, 1), repeat=9))
print('верхний ряд', A, ' нижний ряд', B, ' произведение', A * B)
print('N =', N)
assert N == A * B
