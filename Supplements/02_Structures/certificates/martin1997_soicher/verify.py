"""Exact integer certificate for BCC16.17(b). Python 3 + NumPy."""
import re
from pathlib import Path
from itertools import combinations
from collections import Counter
import numpy as np
# The last matrix of the documented nine length-24 Type II codes is Golay.
s=(Path(__file__).parent/'../rowlinson1999_witt/24-II.magma').read_text()
c=re.findall(r'LinearCode<GF\(2\),24\|(.*?)>',s,re.S)[-1]
rows=[sum(int(v)<<i for i,v in enumerate(re.findall('[01]',r))) for r in re.findall(r'\[([01,\s]+)\]',c)]
G=[0]
for r in rows:G += [x^r for x in G]
assert len(set(G))==4096 and min(x.bit_count() for x in G if x)==8
assert all(x.bit_count()%4==0 for x in G)
C=set(x>>2 for x in G)
M=sorted(x for x in C if x.bit_count()==6)
V=sorted(x for x in C if x.bit_count()==11 and x<(x^((1<<22)-1)))
assert len(C)==4096 and len(M)==77 and len(V)==672
assert all((v^((1<<22)-1)) in C for v in V)
W=np.array([[(v^m).bit_count()==11 for v in V] for m in M],dtype=np.int64)
assert np.all(W.sum(axis=1)==480) and np.all(W.sum(axis=0)==55)
A=(W.T@W==43).astype(np.int64)
assert np.all(A.sum(axis=0)==110) and not np.any(A.diagonal()) and np.array_equal(A,A.T)
I=np.eye(672,dtype=np.int64)
# Projector polynomials; their traces divided by denominators give eigenspace dimensions.
eigs=[110,26,2,-10];dims=[1,55,385,231]
for ev,d in zip(eigs,dims):
 Q=I.copy();den=1
 for f in eigs:
  if f!=ev:Q=Q@(A-f*I);den*=ev-f
 assert np.trace(Q)==d*den
 assert not np.any(Q@(A-ev*I))
print('exact spectrum',list(zip(eigs,dims)),flush=True)
P=[(i,j) for i,j in combinations(range(77),2) if (M[i]&M[j]).bit_count()==2]
assert len(P)==2310
R=np.array([W[i]*W[j] for i,j in P],dtype=np.int64)
assert np.all(R.sum(axis=1)==336)
# Every rank-1 incidence is linked by at least one rank-2 incidence.
cover=np.zeros_like(W)
for (i,j),r in zip(P,R):cover[i]|=r;cover[j]|=r
assert np.array_equal(cover,W)
J=np.ones_like(I)
assert np.array_equal(W@A,26*W+60*np.ones_like(W))
# Above: (110-26)*480/672=60.
# Pair rows annihilate the -10 eigenspace (E3).
F=(A-110*I)@(A-26*I)@(A-2*I)
assert not np.any(R@F)
def rankmod(X,p=101):
 X=X.copy()%p;k=0
 for j in range(X.shape[1]):
  nz=np.flatnonzero(X[k:,j])
  if not len(nz):continue
  i=k+nz[0];X[[k,i]]=X[[i,k]]
  X[k]=X[k]*pow(int(X[k,j]),-1,p)%p
  X[k+1:]=(X[k+1:]-X[k+1:,j,None]*X[k,None,:])%p
  k+=1
  if k==X.shape[0]:break
 return k
assert rankmod(W)==56
print('rank W1 mod 101 =56; rowspace E0+E1 exactly',flush=True)
assert rankmod(R)==441
print('rank W2 mod 101 =441; rowspace E0+E1+E2 exactly',flush=True)
print('PASS: Q-poset ranks (1,77,2310,672), row masses (672,480,336,1).',flush=True)
# Martin's optional stronger equalities, including full row rank.
import json
cert=json.loads((Path(__file__).parent/'basis.json').read_text())
S=cert['level1'];T=list(map(tuple,cert['level2']))
assert len(S)==56==len(set(S)) and len(T)==441==len(set(T))
assert all(i in S and j in S and (i,j) in P for i,j in T)
Wb=W[S];Rb=np.array([W[i]*W[j] for i,j in T],dtype=np.int64)
assert rankmod(Wb)==56 and rankmod(Rb)==441
cover=np.zeros_like(W)
for (i,j),r in zip(T,Rb):cover[i]|=r;cover[j]|=r
assert np.array_equal(cover[S],Wb)
assert np.all(Rb.sum(axis=1)==336) and np.all(Wb.sum(axis=1)==480)
print('PASS stronger Q-poset ranks (1,56,441,672): full row ranks, all rank1–rank3 flags covered by chosen rank2.',flush=True)
