import sys
sys.path.insert(0,'../rowlinson1999_witt')
from code_graphs import codes
from itertools import combinations
import numpy as np
from collections import Counter
C=set(x>>2 for x in list(codes())[-1])
M=sorted(x for x in C if x.bit_count()==6)
V=sorted(x for x in C if x.bit_count()==11 and x<(x^((1<<22)-1)))
print(len(C),len(M),len(V))
def span(rows):
 C={0}
 for r in rows:C|={x^r for x in C}
 return C
inf=21
L=[x for x in M if x>>inf&1]
H=[x for x in M if not x>>inf&1]
D=span([x^L[0] for x in L])
print('line diff span',len(D),'line span',len(span(L)),'all M span',len(span(M)))
print('dual?', all((x&y).bit_count()%2==0 for x in D for y in C))
print('dual from differences all M',len(span([x^L[0] for x in M])),all((x&y).bit_count()%2==0 for x in span([x^L[0] for x in M]) for y in C))
S=[x if not x>>inf&1 else x^((1<<22)-1) for x in V]
print('line profiles',Counter(tuple(sorted(Counter((x&m).bit_count() for m in L).items())) for x in S))
print('hexad profiles',Counter(tuple(sorted(Counter((x&m).bit_count() for m in H).items())) for x in S))
from itertools import combinations
LL=[m^ (1<<inf) for m in L]
points=[i for i in range(22) if i!=inf]
O=[]
for Q in combinations(points,6):
 s=sum(1<<i for i in Q)
 if all((s&l).bit_count() in (0,2) for l in LL):O.append(s)
assert len(O)==168
front={(s|l) for s in O if s not in H for l in LL if not s&l}
assert len(front)==672 and front==set(S)
print('outside hyperovals + external lines',len(front),front==set(S),flush=True)
# Orbit-free adjacency rule through S xor T and hexad counting? compute by overlap size.
from collections import defaultdict
B=defaultdict(Counter)
for i,j in combinations(range(len(S)),2):
 x,y=S[i],S[j];b=sum((x&m).bit_count()==(y&m).bit_count()==3 for m in M)
 B[(x&y).bit_count()][b]+=1
print('overlap-vs-adjacency',dict(B))
