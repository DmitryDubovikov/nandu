from lin import check
check('E09 посуда', [((1,1,1),120), ((1-2,1,-1),0), ((-3,2-3,3),0)], (20,60,40))
s,p,m=20,60,40
assert s+p==2*s+m and 2*p+3*m==3*(s+p)
