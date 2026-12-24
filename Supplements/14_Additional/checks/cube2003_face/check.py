from itertools import combinations
V=[8,7,3,6,4,1,5,2]
E=dict(zip(((i,j) for i,j in combinations(range(8),2) if (i^j).bit_count()==1),[14,9,10,16,18,20,19,11,12,17,15,13]))
F=[([v for v in range(8) if (v>>i)&1==b],f) for (i,b),f in zip(((i,b) for i in range(3) for b in (0,1)),[26,22,21,25,24,23])]
assert sorted(V)==list(range(1,9))
assert sorted(V+list(E.values())+[f for _,f in F])==list(range(1,27))
ws=[]
for S,f in F:
 v=sum(V[x] for x in S)
 e=sum(w for (x,y),w in E.items() if x in S and y in S)
 ws.append(v+e+f);print(S,v,e,f,v+e+f)
assert sorted(ws)==list(range(92,108,3))
print('PASS')
