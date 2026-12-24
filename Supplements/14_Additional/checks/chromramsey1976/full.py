"""Read every prescribed map, check source colourings and exhaust all lower-bound searches."""
from audit_lower import test, decode, P
from hashlib import sha256
from itertools import combinations
import gzip
import numpy as np

def get(name):
    return (P/name).read_text().strip()

for n,source,count,digest in [
  (12,'L?w_bLIOCMTGa_',1449166,'c6a60ee177e00c1168259a5bd464f9cfa5a5b471ae2ba1811e7b3faf23144e7a'),
  (13,get('g13.g6'),1184231,'a2f8f422b5bf6ebf00f95e58da9a4ba6134f437d458fc36f55434e93247bdf74')]:
  order,edges=decode(source)
  size=2+(n*(n-1)//2+5)//6
  checked=0
  sha=sha256()
  for i in (1,2):
    a=gzip.decompress((P/f'{n}-{i}-catalog.g6.gz').read_bytes())
    sha.update(a)
    b=gzip.decompress((P/f'{n}-{i}-maps.bin.gz').read_bytes())
    x=np.frombuffer(a,dtype=np.uint8).reshape(-1,size)
    y=np.frombuffer(b,dtype=np.uint8).reshape(-1,order+1)
    assert len(x)==len(y) and (x[:,0]==n+63).all() and (x[:,-1]==10).all()
    assert y[:,0].max()<=1 and y[:,1:].max()<n
    for lo in range(0,len(y),30000):
        z=y[lo:lo+30000]
        G=x[lo:lo+len(z),1:-1]-63
        assert G.max()<=63
        for u,v in edges:
            r,s=z[:,1+u],z[:,1+v]
            assert (r!=s).all()
            k=np.maximum(r,s)
            pos=k*(k-1)//2+np.minimum(r,s)
            val=(G[np.arange(len(z)),pos//6]>>(5-pos%6))&1
            assert (val!=z[:,0]).all()
    checked+=len(y)
  assert checked==count and sha.hexdigest()==digest
  print(n,checked,'upper maps and catalogue digest PASS',flush=True)

lines=get('smaller_replay.log').splitlines()
def images(source,targets,row,obs):
    n,E=decode(get(source))
    c=list(map(int,lines[row].split()))
    test((n,E),decode(obs),c)
    for i,(m,O) in enumerate(targets,1):
        f=list(map(int,lines[row+i].split()))
        assert len(f)==n and min(f)>=0 and max(f)<m
        assert all(tuple(sorted((f[a],f[b]))) in O for a,b in E)
    print(source,n,len(E),'verified',flush=True)
targets=list(map(decode,get('r44_16.g6').splitlines()))
assert len(targets)==2
images('small16.g6',targets,1,get('f15.g6'))
squares={x*x%17 for x in range(1,17)}
images('small17.g6',[(17,{(i,j) for i,j in combinations(range(17),2) if (i-j)%17 in squares})],
       7,get('r44_16.g6').splitlines()[0])
import audit_maps15

