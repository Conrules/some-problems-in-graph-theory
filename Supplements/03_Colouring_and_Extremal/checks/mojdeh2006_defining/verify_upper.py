# Explicit bases and repeatable 4-column blocks. Each tuple is (colors, parent directions).
S=((0,1,2),(0,-1,-1))
T=((1,0,3),(2,-1,-1))
W3=[S,((1,2,0),(2,-1,-1)),((3,0,1),(-1,1,0))]
W5=[S,T,((2,1,0),(-1,0,1)),((0,3,1),(1,2,-1)),((3,2,0),(-1,2,1))]
B5=[((0,1,2),(1,-1,2)),((2,0,3),(-1,1,2)),W5[-2],W5[-1]]
W7=[S,T,((2,1,0),(2,-1,1)),((3,0,2),(2,1,-1)),((1,3,0),(-1,2,1)),((0,2,3),(1,-1,2)),((3,0,1),(-1,1,2))]
B7=[((0,1,2),(1,2,-1)),W7[4],W7[5],W7[6]]
def local_ok(a,b,c):
 x,px=a;y,py=b;z,pz=c
 assert len(set(y))==3 and all(v!=w for v,w in zip(x,y))
 for j,t in enumerate(py):
  if t<0:continue
  candidates=[y[k] for k in range(3) if k!=j]+[x[j],z[j]]
  if t==1:
   other=next(k for k in range(3) if k!=j and py[k]>=0)
   candidates.remove(y[other])
  elif t==2:candidates.remove(x[j])
  elif t==3:candidates.remove(z[j])
  assert len(set(candidates))==3
 for j in range(3):
  if px[j]>=0 and py[j]>=0: assert (px[j]==3) != (py[j]==2)
  else:assert px[j]!=3 and py[j]!=2
def valid(w,extra=2):
 n=len(w);c=[v for t,p in w for v in t];U={3*i+j for i,(t,p) in enumerate(w) for j,d in enumerate(p) if d>=0}
 assert 3*n-len(U)==n+extra
 for i in range(n):local_ok(w[i-1],w[i],w[(i+1)%n])
 # independent singleton simulation
 def neighbors(v):
  i,j=divmod(v,3);return [3*i+k for k in range(3) if j!=k]+[3*((i-1)%n)+j,3*((i+1)%n)+j]
 known=set(range(3*n))-U
 while U:
  possible=[v for v in U if len({c[j] for j in neighbors(v) if j in known})==3]
  assert possible
  for v in possible:assert c[v] not in {c[j] for j in neighbors(v) if j in known}
  known.update(possible);U.difference_update(possible)
 return True
for w,b in ((W5,B5),(W7,B7)):
 assert b[-2:]==w[-2:]
 assert valid(w) and valid(w+b)
 for j in range(len(b)):
  p=(w[-2:]+b)[j:j+3];local_ok(*p)
 assert b[-1][1][0]==-1
 for r in range(1,51):assert valid(w+b*r)
assert valid(W3)
print('PASS: r=3 and 5+4t,7+4t for all t>=0 by period-4 local certificate; direct forcing checks through r=207')

# Independent reproof of the already-established even upper bound.
W4=[S,((1,3,0),(-1,0,1)),W7[-2],W7[-1]]
W6=[S,((1,3,0),(-1,0,1)),((0,2,3),(1,2,-1)),((2,1,0),(-1,2,1)),W5[-2],W5[-1]]
for w,b in ((W4,B7),(W6,B5)):
 assert b[-2:]==w[-2:]
 assert valid(w,1) and valid(w+b,1)
 for j in range(4):local_ok(*(w[-2:]+b)[j:j+3])
 for t in range(1,31):assert valid(w+b*t,1)
print('PASS: independent even upper r=4+4t,6+4t, one double-pinned column')
