from itertools import combinations
V=list(range(8))
E=[(u,v) for u,v in combinations(V,2) if (u^v).bit_count()==1]
p=[3,7,2,4,1,8,6,5]
q=[13,20,19,18,14,12,17,11,10,9,16,15]
f=[21,24,26,23,25,22]
assert sorted(p+q+f)==list(range(1,27))
W=[]
for i in range(3):
 for b in range(2):
  S={u for u in V if u>>i&1==b}
  T=[k for k,(u,v) in enumerate(E) if u in S and v in S]
  assert len(S)==len(T)==4
  W.append(sum(p[u] for u in S)+sum(q[k] for k in T)+f[2*i+b])
assert sorted(W)==list(range(92,108,3))
print('PASS six faces',W)
