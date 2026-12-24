from itertools import product,combinations
from collections import Counter
def canon(v):
 for x in v:
  if x: return tuple(t*x for t in v)
P=sorted({canon(v) for v in product((-1,0,1),repeat=3) if any(v)})
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
assert len(P)==13
L={a:{i for i,b in enumerate(P) if dot(a,b)%3==0} for a in P}
assert all(len(S)==4 for S in L.values())
assert all(len(L[a]&L[b])==1 for a,b in combinations(P,2))
S=[a for a in P if sum(x!=0 for x in a)<=2]
assert len(S)==9
assert all(L[a]=={i for i,b in enumerate(P) if dot(a,b)==0} for a in S)
assert all(dot((1,4,16),b)!=0 for b in P)
c=Counter()
for rem in combinations(P,3):
 chosen=set(P)-set(rem)
 t=Counter(sum(i in L[a] for a in chosen) for i in range(13))
 assert t[2] < 3+t[4]
 c[(t[2],t[3],t[4])]+=1
print('9 lines exact incidences verified; 286 omitted-three cases:',c)
assert sum(c.values())==286
