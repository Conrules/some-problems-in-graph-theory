from itertools import combinations
n=13
def adj(x,y):return (x-y)%n in {3,4,6,7,9,10}
P=[0,4,8,12]
for a in range(n):
 S=[{(a+i)%n for i in range(j,j+3)} for j in range(1,13,3)]
 C=[{(a+j+3*i)%n for i in range(4)} for j in range(1,4)]
 for L,k,edge in [(S,3,False),(C,4,True)]:
  assert set.union(*L)==set(range(n))-{a}
  assert all(len(X)==k and all(adj(u,v)==edge for u,v in combinations(X,2)) for X in L)
  assert sum(map(len,L))==n-1
assert [(i,j) for i,j in combinations(range(4),2) if adj(P[i],P[j])]==[(0,1),(1,2),(2,3)]
for v in set(range(n))-set(P):
 assert sum(adj(v,u) for u in P)==2
print('PASS: all 13 deletions, induced P4, nine outside profiles')
