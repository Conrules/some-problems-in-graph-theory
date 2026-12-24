"""Independent certificate checker for simultaneous cyclic palette signatures.
Uses middle-mask transposed incidence maps instead of generation engine.
"""
import json,sys
from collections import defaultdict
from functools import lru_cache

class Check:
    def __init__(self,t,D):
        self.t=t;self.M=1<<t;self.full=self.M-1;self.D=D
        self.I={sum(1<<((i+j)%t) for j in range(d)) for i in range(t) for d in range(1,min(t,D)+1)}
    @staticmethod
    def ints(s):
        while s:
            bit=s&-s;s^=bit;yield bit.bit_length()-1
    @lru_cache(maxsize=None)
    def pairs(self,s):
        return tuple(divmod(i,self.M) for i in self.ints(s))
    @lru_cache(maxsize=None)
    def rows(self,s):
        D=defaultdict(int)
        for x,y in self.pairs(s):D[x]|=1<<y
        return dict(D)
    @lru_cache(maxsize=None)
    def columns(self,s):
        D=defaultdict(int)
        for x,y in self.pairs(s):D[y]|=1<<x
        return dict(D)
    @lru_cache(maxsize=None)
    def serial(self,a,b):
        out=0
        # For every feasible middle pair, Cartesian product of true terminal masks.
        for p,U in self.columns(a).items():
            V=0
            for q,Y in self.rows(b).items():
                if p&q==0 and (p|q) in self.I:V|=Y
            if V:
                for u in self.ints(U):out|=V<<(self.M*u)
        return out
    @lru_cache(maxsize=None)
    def closed(self,a):
        out=0
        for x,y in self.pairs(a):
            for z in self.ints(self.full&~(x|y)):
                m=1<<z;out|=1<<((x|m)*self.M+(y|m))
        return out
    @lru_cache(maxsize=None)
    def attached(self,a,v,s):
        out=0
        for x,y in self.pairs(a):
            for z in self.ints(v):
                if s==0 and x&z==0:out|=1<<((x|z)*self.M+y)
                if s==1 and y&z==0:out|=1<<(x*self.M+(y|z))
        return out
    @lru_cache(maxsize=None)
    def forgotten(self,a,s):
        out=0
        for x,y in self.pairs(a):
            if s==0 and y in self.I:out|=1<<x
            if s==1 and x in self.I:out|=1<<y
        return out
    def base(self):return sum(1<<(self.M*(1<<c)+(1<<c)) for c in range(self.t))
    def accept(self,s):return any(x in self.I or x==0 for x in self.ints(s))

def verify(path):
    j=json.load(open(path));assert j['status']=='closed'
    D=j['D'];Ts=j['t'];Ts=[Ts] if isinstance(Ts,int) else Ts
    C=[Check(t,D) for t in Ts];B=defaultdict(list);N=0
    for e in j['states']:
        k=(e['kind'],e['du'],e['dv'],bool(e['hasD']))
        assert k[0] in ('R','P','V') and 0<=k[1]<=D and 0<=k[2]<=D
        if k[0]=='P':assert 1<=k[1]<D and 1<=k[2]<D
        if k[0]=='R':assert min(k[1:3])>=1
        if k[0]=='V':assert k[2]==0
        if max(k[1:3])==D:assert k[3]
        sig=tuple(int(z,16) for z in (e['sigs'] if 'sigs' in e else [e['sig']]))
        assert len(sig)==len(C)
        for c,s in zip(C,sig):
            if k[0]=='V':assert all(x<=c.full and x.bit_count()==k[1] for x in c.ints(s))
            else:assert all(x<=c.full and x.bit_count()==k[1] and y.bit_count()==k[2] for x,y in c.pairs(s))
        if k[0]=='V' and k[3]:assert any(c.accept(s) for c,s in zip(C,sig)),('nonaccepting terminal state',k)
        B[k].append(sig);N+=1
    counts=defaultdict(int)
    @lru_cache(maxsize=300000)
    def covered(k,s):
        return any(all(x&y==x for x,y in zip(v,s)) for v in B.get(k,[]))
    def ck(k,s,label):
        assert covered(k,s),('uncovered',k,label)
        counts[label]+=1
    ck(('V',0,0,False),tuple(1 for c in C),'base')
    ck(('R',1,1,D==1),tuple(c.base() for c in C),'base')
    R=[(k,s) for k,v in B.items() if k[0]=='R' for s in v]
    P=[(k,s) for k,v in B.items() if k[0]=='P' for s in v]
    V=[(k,s) for k,v in B.items() if k[0]=='V' for s in v]
    for ka,a in R+P:
        _,u,w,fa=ka
        for kb,b in R:
            _,z,v,fb=kb
            if w+z>D or u>=D or v>=D:continue
            ck(('P',u,v,fa or fb or w+z==D),tuple(c.serial(x,y) for c,x,y in zip(C,a,b)),'series')
    for k,p in P:
        u,v=k[1]+1,k[2]+1
        ck(('R',u,v,k[3] or u==D or v==D),tuple(c.closed(x) for c,x in zip(C,p)),'close')
    for k,a in R:
        for side in (0,1):
            ck(('V',k[1+side],0,k[3]),tuple(c.forgotten(x,side) for c,x in zip(C,a)),'forget')
        for kv,v in V:
            for side in (0,1):
                u,w=k[1]+(kv[1] if side==0 else 0),k[2]+(kv[1] if side==1 else 0)
                if max(u,w)>D:continue
                ck(('R',u,w,k[3] or kv[3] or u==D or w==D),tuple(c.attached(x,y,side) for c,x,y in zip(C,a,v)),'attach')
    print('PASS independent simultaneous grammar',path,'D',D,'palettes',Ts,'states',N,'operations',dict(counts),flush=True)
if __name__=='__main__':
    for p in sys.argv[1:]:verify(p)
