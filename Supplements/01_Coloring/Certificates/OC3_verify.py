"""Independent set-based verifier of OC2 finite grammar closure.
No state-generation engine is imported. A certificate includes conservative
terminal signatures; coverage by subsets and acceptance imply every rooted
graph in the grammar is colorable.
"""
import json,sys
from collections import defaultdict
from itertools import product

def verify(path):
    J=json.load(open(path));t=J['t'];D=J['D'];assert J['status']=='closed'
    full=(1<<t)-1
    I={sum(1<<((i+j)%t) for j in range(d)) for i in range(t) for d in range(1,min(t,D)+1)}
    B=defaultdict(list);N=0
    def decode(s,k):
        mask=int(s,16);bits=set()
        while mask:
            a=mask&-mask;mask-=a;bits.add(a.bit_length()-1)
        if k[0]=='V':
            assert all(x<=full and x.bit_count()==k[1] for x in bits)
            return frozenset(bits)
        out=frozenset((x>>t,x&full) for x in bits)
        assert all(x<=full and x.bit_count()==k[1] and y.bit_count()==k[2] for x,y in out)
        return out
    for state in J['states']:
        k=(state['kind'],state['du'],state['dv'],state['hasD'])
        assert k[0] in ('R','P','V') and 0<=k[1]<=D and 0<=k[2]<=D
        if k[0]=='P':assert 1<=k[1]<D and 1<=k[2]<D
        if k[0]=='R':assert min(k[1],k[2])>=1
        if k[0]=='V':assert k[2]==0
        if max(k[1:3])==D:assert k[3]
        B[k].append(decode(state['sig'],k));N+=1
    count=defaultdict(int)
    def cover(k,s,label):
        assert any(v<=s for v in B[k]),('UNCOVERED',label,k,s)
        count[label]+=1
    cover(('V',0,0,False),{0},'base')
    cover(('R',1,1,D==1),{(1<<c,1<<c) for c in range(t)},'base')
    # Freeze inventory before loops (cover access shouldn't create new keys).
    R=[(k,s) for k,v in B.items() if k[0]=='R' for s in v]
    P=[(k,s) for k,v in B.items() if k[0]=='P' for s in v]
    V=[(k,s) for k,v in B.items() if k[0]=='V' for s in v]
    for k,s in V:
        if k[3]:assert any(x in I or x==0 for x in s),('BAD rooted signature',k)
    for (ka,a),(kb,b) in product(R+P,R):
        _,u,w,fa=ka;_,z,v,fb=kb
        if w+z>D or u>=D or v>=D:continue
        out={(x,y) for x,p in a for q,y in b if not p&q and (p|q) in I}
        cover(('P',u,v,fa or fb or w+z==D),out,'series')
    for k,p in P:
        out={(x|1<<c,y|1<<c) for x,y in p for c in range(t) if not ((x|y)>>c&1)}
        u,v=k[1]+1,k[2]+1
        cover(('R',u,v,k[3] or u==D or v==D),out,'close')
    for k,a in R:
        cover(('V',k[1],0,k[3]),{x for x,y in a if y in I},'forget')
        cover(('V',k[2],0,k[3]),{y for x,y in a if x in I},'forget')
        for kv,v in V:
            for side in (0,1):
                u,w=k[1]+(kv[1] if side==0 else 0),k[2]+(kv[1] if side==1 else 0)
                if max(u,w)>D:continue
                if side==0:out={(x|z,y) for x,y in a for z in v if not x&z}
                else:out={(x,y|z) for x,y in a for z in v if not y&z}
                cover(('R',u,w,k[3] or kv[3] or u==D or w==D),out,'attach')
    print('PASS independent grammar certificate',path,'t',t,'D',D,'states',N,'operations',dict(count))
if __name__=='__main__':
    for p in sys.argv[1:]:verify(p)
