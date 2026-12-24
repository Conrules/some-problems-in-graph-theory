# state: (row colors, mask of uncolored, outparent direction per row).
# parent = 0(root),1(internal),2(left),3(right); -1 fixed
from itertools import permutations
from collections import deque,Counter
P=list(permutations(range(4),3))
states=[]
for c in P:
 for p in range(3):
  u=[i for i in range(3) if i!=p]
  for i,j in (u,u[::-1]):
   for d in (0,2,3):
    par=[-1]*3;par[i]=1;par[j]=d
    states.append((c,tuple(par)))
N=len(states)
# fix special colors 0,1,2 via arbitrary global color permutation, uncolored row0
for d in (0,2,3):states.append(((0,1,2),(d,-1,-1)))
def pair(a,b):
 c,p=states[a];d,q=states[b]
 if any(x==y for x,y in zip(c,d)):return False
 for i in range(3):
  both=p[i]>=0 and q[i]>=0
  if both:
   if (p[i]==3)+(q[i]==2)!=1:return False
  elif p[i]==3 or q[i]==2:return False
 # regular consecutive same pinned row -> C4 obstruction
 if a<N and b<N and p.index(-1)==q.index(-1):return False
 return True
def triple(a,b,c):
 x,_=states[a];y,p=states[b];z,_=states[c]
 for i in range(3):
  if p[i]<0:continue
  co=[y[j] for j in range(3) if i!=j and not(p[i]==1 and p[j]>=0)]
  if p[i]!=2:co.append(x[i])
  if p[i]!=3:co.append(z[i])
  if len(set(co))!=3:return False
 return True
succ=[[j for j in range(N+3) if pair(i,j)] for i in range(N+3)]
# memoized transitions over two ordinary states
from functools import lru_cache
@lru_cache(None)
def nxt(a,b):return tuple(c for c in succ[b] if c<N and triple(a,b,c))

def main():
 print('regular states',N,'pairs',sum(sum(c<N for c in s) for s in succ[:N]),flush=True)
 nr=0
 # case-specific search starting with (special, first regular); preserve first to close at special
 for s in range(N,N+3):
  for f in succ[s]:
   if f>=N:continue
   # path length of number of regular states (odd original means even regular count)
   start=(s,f,1);Q=deque([start]);prev={start:None}
   while Q:
    a,b,par=Q.popleft()
    if par==0 and a<N and s in succ[b] and triple(a,b,s) and triple(b,s,f):
     chain=[];t=(a,b,par)
     while t:
      chain.append(t[1]);t=prev[t]
     chain.reverse()
     print('ODD WITNESS',len(chain)+1,[states[i] for i in [s]+chain],flush=True);return False
    for c in nxt(a,b):
     t=(b,c,1-par)
     if t not in prev:prev[t]=(a,b,par);Q.append(t)
   nr+=len(prev)
  print('special mode',states[s], 'cumulative reach',nr,'cache',nxt.cache_info(),flush=True)
 print('NO odd cyclic word; exact finite-state closure')
 return True
if __name__=="__main__":assert main()
