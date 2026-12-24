from itertools import combinations,permutations
from functools import lru_cache
n=10
E={tuple(sorted((i,(i+1)%5))) for i in range(5)}|{(0,2),(1,3)}
E|={tuple(sorted((w,i))) for i,w in enumerate(range(5,10))}|{tuple(sorted((w,(i+1)%5))) for i,w in enumerate(range(5,10))}
A=[set() for _ in range(n)]
for u,v in E:A[u].add(v);A[v].add(u)

def clique(S):return all(v in A[u] for u,v in combinations(S,2))
def bip(S):
 C={}
 for u in S:
  if u in C:continue
  C[u]=0;q=[u]
  for v in q:
   for w in A[v]&S:
    if w in C:
     if C[w]==C[v]:return False
    else:C[w]=1-C[v];q.append(w)
 return True
T=[set(t) for t in combinations(range(n),3) if clique(t)]
nu=max(k for k in range(1,len(T)+1) if any(sum(map(len,ts))==len(set().union(*ts)) for ts in combinations(T,k)))
tau=min(k for k in range(n+1) if any(all(t&set(s) for t in T) for s in combinations(range(n),k)))
a2=max(k for k in range(n+1) if any(bip(set(s)) for s in combinations(range(n),k)))
assert (nu,tau,a2,n-nu)==(2,3,7,8)
# Direct 3-colourability of core (and every subgraph by restriction), no triangle-free induced odd cycle on at most 5.
assert all(not all(A[v]&set(S) for v in S) or bip(set(S)) or any(clique(t) for t in combinations(S,3)) for k in range(6) for S in combinations(range(5),k))
# Search odd cycles with possible attached external triangle at every edge. Crossing criterion exact.
cycles=[]
for k in range(3,n+1,2):
 for S in combinations(range(n),k):
  s=S[0]
  for P in permutations(S[1:]):
   if P[0]>P[-1]:continue
   C=(s,)+P
   if not all(C[(i+1)%k] in A[C[i]] for i in range(k)):continue
   if not all((A[C[i]]&A[C[(i+1)%k]])-set(C) for i in range(k)):continue
   chords={(i,j) for i,j in combinations(range(k),2) if j-i not in (1,k-1) and C[j] in A[C[i]]}
   crossing=any((i<a<j<b or a<i<b<j) for i,j in chords for a,b in chords)
   cycles.append((C,crossing));assert crossing
assert cycles==[((0,1,2,3,4),True)]
print('PASS: alpha2=7 theta2=8; unique all-winged odd cycle has crossing chords')
