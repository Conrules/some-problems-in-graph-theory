from code_graphs import codes, graph, comps
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
allcodes=list(codes())
assert len(allcodes)==9
# An independent check that the nine code types are pairwise inequivalent.
invariants=[]
for C in allcodes:
 tetrads=[x for x in C if x.bit_count()==4]
 incidence=[{i for i in range(24) if x>>i&1} for x in tetrads]
 N=[{j for B in incidence if i in B for j in B if i!=j} for i in range(24)]
 invariants.append((len(tetrads),tuple(sorted(map(len,comps(N))))))
print('Type invariants',invariants)
assert len(set(invariants))==9
bounds=[]
for j,C in enumerate(allcodes):
 assert all((a&b).bit_count()%2==0 for a in C[:13] for b in C) # auxiliary; full doubly-even linearity already implies orthogonality
 mind=min(x.bit_count() for x in C if x)
 assert mind==(8 if j==8 else 4)
 if j==8:
  V=[x for x in C if x.bit_count()==8]
  assert len(V)==759 and all((x&y).bit_count()<=4 for x,y in combinations(V,2))
  assert len(V)*comb(8,5)==comb(24,5)
  print('Golay: 759 octads, any two intersect <=4; 5-design by counting')
  continue
 details=Counter()
 for i in range(24):
  V,N=graph(C,i); cc=comps(N)
  bound=0
  for A in cc:
   ds={len(N[v]) for v in A}
   assert len(ds)==1,(j,i,A,ds)
   d=next(iter(ds))
   bound += 1 if d==0 else len(A)//2
  details[(len(V),bound)] +=1
 assert max(v[1] for v in details)<=125
 bounds.append(max(v[1] for v in details))
 print('code',j+1,'(octads,upper bound): coordinate count',dict(details))
assert max(bounds)==125
C=allcodes[5]; V,N=graph(C,0); chosen=[]
for A in comps(N):
 c={A[0]:0};q=[A[0]]
 for v in q:
  for w in N[v]:
   if w not in c:c[w]=1-c[v];q.append(w)
   else:assert c[w]!=c[v]
 chosen += [V[v] for v in A if c[v]==0]
assert len(chosen)==125 and all(v&1 and v.bit_count()==8 for v in chosen)
assert all((x&y).bit_count() in (2,4) for x,y in combinations(chosen,2))
B={0}
for v in chosen:B|={x^v for x in B}
assert B==set(C) and len(B)==4096
assert len(V)==245<253
out=Path(__file__).parent/'witness125.txt'
data='\n'.join(' '.join(str(i) for i in range(1,24) if v>>i&1) for v in chosen)+'\n'
if out.exists():assert out.read_text()==data
else:out.write_text(data)
print('Witness 125: all 7750 pairs intersect in 1 or 3 on {1,...,23}; span full code dimension 12; only 245 candidate blocks, below required 253.')
print('PASS: threshold 126 using the nine Type II length-24 code classification.')
