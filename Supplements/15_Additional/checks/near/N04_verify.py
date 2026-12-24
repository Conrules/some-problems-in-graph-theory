"""Independent certificate verification, no state generation or graph enumeration."""
import gzip,json,sys,time
from collections import defaultdict
B,K,T=2,1,11
path=sys.argv[1] if len(sys.argv)>1 else "N04_certificate.json.gz"
d=json.load(gzip.open(path,"rt"))
R=[frozenset((tuple(a),tuple(b)) for a,b in s) for s in d['R']]
P=[frozenset(((a,tuple(s)),(b,tuple(t))) for a,s,b,t in p) for p in d['P']]
assert all(R) and all(P) and len(R)==105 and len(P)==207
assert all(any(a[3]==-1 for a,b in r) for r in R)
states=sorted({x for r in R for p in r for x in p}|{s for p in P for e in p for c,s in e})
ep=[(c,s) for c in range(-B,B+1) for s in states]
idx={x:i for i,x in enumerate(ep)}
def spectrum(e):
 c,(s,j,L,h)=e
 assert s in (-1,1) and 0<=j<=1 and 1<=L<=11
 # Minimal legitimate representative for each descriptor.
 N=L if L<11 else max(11,h+2)
 assert h==-1 or 0<h<N-1
 assert j<N and h!=j
 return set(c+s*(i-j) for i in range(N) if i!=h)
S=[spectrum(x) for x in ep]
def near(X):
 return len(X)>0 and max(X)-min(X)+1-len(X)<=1
def dirs(X):
 if not near(X) or 0 not in X:return []
 ans=[]
 for s,b in [(1,min(X)),(-1,max(X))]:
  j=-s*b
  if not 0<=j<=1:continue
  L=max(X)-min(X)+1
  absent=next((i for i in range(L) if b+s*i not in X),-1)
  ans.append((s,j,min(11,L),min(11,absent)))
 return ans
compat=[]
for i,A in enumerate(S):
 compat.append([j for j,U in enumerate(S) if A.isdisjoint(U) and near(A|U)])
add=[dirs(A|{0}) if 0 not in A else [] for A in S]
def mat(p):
 D=defaultdict(int)
 for e,f in p:D[idx[e]]|=1<<idx[f]
 return dict(D)
def lift(r):
 return {((c,a),(c,b)) for a,b in r for c in range(-2,3)}
LR=[mat(lift(r)) for r in R]
MP=[mat(p) for p in P]
# Minimal antichain certificate: only coverage of each result is needed.
frequency=defaultdict(int)
for p in P:
 for e,f in p:frequency[idx[e],idx[f]]+=1
bank=[]
for p,m in zip(P,MP):
 a,b=min(((idx[e],idx[f]) for e,f in p),key=lambda ab:frequency[ab])
 bank.append((len(p),a,1<<b,m))
bank.sort(key=lambda x:x[0])
def covered_p(m):
 size=sum(x.bit_count() for x in m.values())
 for n,a,b,q in bank:
  if n>size:break
  if m.get(a,0)&b and all(x&m.get(y,0)==x for y,x in q.items()):return True
 return False
def covered_r(r):
 return any(q<=r for q in R)
base={(a,b) for a in [(-1,0,1,-1),(1,0,1,-1)] for b in [(-1,0,1,-1),(1,0,1,-1)]}
assert covered_r(base)
# Compute each endpoint's possible suffixes in an R, after a legal middle join.
def suffixes(m):
 out=[]
 for row in compat:
  val=0
  for j in row:val|=m.get(j,0)
  out.append(val)
 return out
suffix=[suffixes(x) for x in LR]
def compose(M,S):
 out={}
 for a,bits in M.items():
  value=0
  while bits:
   m=bits&-bits;value|=S[m.bit_length()-1];bits^=m
  if value:out[a]=value
 return out
start=time.time()
for i,m in enumerate(LR):
 for j,t in enumerate(suffix):
  assert covered_p(compose(m,t)),('RR',i,j)
print('all R R',len(R)**2,'seconds',time.time()-start,flush=True)
for i,m in enumerate(MP):
 for j,t in enumerate(suffix):
  assert covered_p(compose(m,t)),('PR',i,j)
 out={(a,b) for e,f in P[i] for a in add[idx[e]] for b in add[idx[f]]}
 assert covered_r(out),('close',i)
 if i%20==0:print('verified P',i,'seconds',time.time()-start,flush=True)
print('PASS',len(R),len(P),'RR',len(R)**2,'PR',len(P)*len(R),'close',len(P),'seconds',time.time()-start,flush=True)
