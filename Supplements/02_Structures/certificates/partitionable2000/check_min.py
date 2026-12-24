from itertools import combinations
E=lambda i,j:tuple(sorted((i,j)))
G={E(i,(i+1)%5) for i in range(5)}|{E(i+5,(i+j)%5) for i in range(5) for j in (2,3)}|{E(i+5,(i+1)%5+5) for i in range(5)}|{(0,5)}
rows=[(0,[[1,8,9],[2,3,5],[4,6,7]],[[1,4,5],[2,6,8],[3,7,9]]),(1,[[0,7,8],[2,5,9],[3,4,6]],[[0,2,6],[3,7,9],[4,5,8]]),(2,[[0,4,7],[1,8,9],[3,5,6]],[[0,6,9],[1,3,7],[4,5,8]])]
for a,C,I in rows:
 for L,b in [(C,1),(I,0)]:
  assert set(sum(L,[]))==set(range(10))-{a} and len(sum(L,[]))==9
  assert all(len(X)==3 and all((E(u,v) in G)==b for u,v in combinations(X,2)) for X in L)
for p in [lambda x:(x+5)%10,lambda x:5*(x//5)+(-x%5)]:
 assert {E(p(u),p(v)) for u,v in G}==G
P=[1,0,5,6]
assert all((E(P[i],P[j]) in G)==(j-i==1) for i,j in combinations(range(4),2))
assert all(sum(E(v,u) in G for u in P)==2 for v in set(range(10))-set(P))
print('PASS: 10-vertex counterexample, 3 deletion orbits, both automorphisms')
