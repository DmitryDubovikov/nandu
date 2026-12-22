from lin import rank
A=[(3,1,2,1),(1,4,1,2),(0,1,1,1)]; q=(2,2,1,1)
assert rank(A)[0]==3 and rank(A+[q])[0]==3
sp={2*t+2*l+w+k for t in range(0,113) for l in range(0,141) for w in range(0,141) for k in [140-l-w] if k>=0 and 3*t+l+2*w+k==335 and t+4*l+w+2*k==325}
print('E12 кафе: спрошенный заказ', sp, '; по отдельности цены не находятся'); assert sp=={260}
for i in range(3): assert rank([a for j,a in enumerate(A) if j!=i]+[q])[0]==3   # без любого чека ответа нет
