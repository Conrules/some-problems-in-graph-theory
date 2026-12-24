"""Exact integer audit of examples. The general result is a hand proof."""
def check(k):
 n=26*k
 u=list(range(10*k));v=list(range(10*k,20*k));z=list(range(20*k,25*k));a=list(range(25*k,26*k))
 E=set()
 def e(x,y):
  assert x!=y; t=tuple(sorted((x,y))); assert t not in E; E.add(t)
 for i in range(10*k):
  e(u[i],u[(i+1)%(10*k)]);e(v[i],u[i]);e(v[i],u[(i+1)%(10*k)])
 for j in range(5*k):
  for q in [u[2*j],u[2*j+1],v[2*j],v[2*j+1],a[j//5]]:e(z[j],q)
 f=[1]*(10*k)+[-1]*(10*k)+[0]*(5*k)+[1]*k
 adj=[set() for _ in range(n)]
 for x,y in E:adj[x].add(y);adj[y].add(x)
 assert max(map(len,adj))==5 and all(len(s) in (3,5) for s in adj)
 assert sum(f)==k and all(f[i]+sum(f[x] for x in s)==1 for i,s in enumerate(adj))
 visited={0};q=[0]
 while q:
  for x in adj[q.pop()]-visited:visited.add(x);q.append(x)
 assert len(visited)==n
for k in (1,2,3,10,100):check(k)
print("PASS equality family samples; general proof is independent of sampling.")
