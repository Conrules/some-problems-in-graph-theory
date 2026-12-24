from automaton import *
def sign(a):
 c,_=states[a];p=c+tuple(x for x in range(4) if x not in c);return sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2
prev=[[] for _ in states]
for a in range(len(states)):
 for b in succ[a]:prev[b].append(a)
n=0
for a in range(N):
 for b in succ[a]:
  if b>=N:continue
  if not any(triple(x,a,b) for x in prev[a]):continue
  if not any(triple(a,b,y) for y in succ[b]):continue
  assert sign(a)^sign(b)==1, (states[a],states[b]);n+=1
  x,p=states[a];y,q=states[b]
  if 3 in p and q[p.index(3)]>=0 and 0 not in q:assert x[p.index(1)]==y[q.index(1)]
  if 2 in q and p[q.index(2)]>=0 and 0 not in p:assert x[p.index(1)]==y[q.index(1)]
print('PASS: ordinary interface sign and early-color invariant',n)
# normalize S=(0,1,2), pin-row0 early1 or pin-row1. Local even possibilities as in proof.
table=set()
for a in range(N,N+3):
 for b in succ[a]:
  if b>=N:continue
  y,q=states[b];pin=q.index(-1);early=q.index(1)
  if pin==2 or (pin==0 and early!=1):continue
  if not any(triple(x,a,b) for x in prev[a]):continue
  zz=[z for z in succ[b] if z<N and triple(a,b,z)]
  if not zz:continue
  if pin==0 and 0 not in q:assert y[0]==3 and y[early]==0
  if sign(b):continue
  if pin==0:
   assert 0 in q and y==(2,3,0) and all(states[z][0][1]==0 for z in zz); k='pin0 root'
  elif states[a][1][0]==3:
   assert 0 in q and y in [(1,0,3),(3,2,1)]
   if y==(3,2,1):assert all(states[z][0][2]==0 for z in zz)
   k='S to root'
  else:
   assert q[0]==2 and y==(1,0,3) and early==2; k='Y to S'
  table.add((k,y,q))
print('PASS: exceptional normalized even possibilities',sorted(table))
