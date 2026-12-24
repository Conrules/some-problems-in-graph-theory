import re
from pathlib import Path
from collections import Counter
def codes():
 s=(Path(__file__).parent/'24-II.magma').read_text()
 cs=re.findall(r'LinearCode<GF\(2\),24\|(.*?)>',s,re.S)
 for c in cs:
  rows=[sum(int(v)<<i for i,v in enumerate(re.findall('[01]',r))) for r in re.findall(r'\[([01,\s]+)\]',c)]
  C=[0]
  for r in rows:C += [x^r for x in C]
  assert len(set(C))==4096 and all(x.bit_count()%4==0 for x in C)
  yield C
def graph(C,i):
 V=[v for v in C if v.bit_count()==8 and v>>i&1]
 N=[{j for j,w in enumerate(V) if (v^w).bit_count()==4} for v in V]
 return V,N
def comps(N):
 S=set(range(len(N))); out=[]
 while S:
  A=set();Q=[S.pop()]
  while Q:
   v=Q.pop();A.add(v)
   for w in N[v]&S:S.remove(w);Q.append(w)
  out.append(sorted(A))
 return out
if __name__=='__main__':
 for j,C in enumerate(codes()):
  stats=Counter()
  for i in range(24):
   V,N=graph(C,i); stats[(len(V),tuple(sorted(Counter(map(len,N)).items())),tuple(sorted(map(len,comps(N)))))] += 1
  print(j,Counter(v.bit_count() for v in C))
  for s,k in stats.items():print(k,s)
