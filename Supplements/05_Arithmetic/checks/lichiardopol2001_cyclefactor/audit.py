from collections import defaultdict
def cover(m,a,b,intervals,chords=(),omit=()):
    V={(0,i) for i in range(a,b+1)}|{(1,i) for i in range(a,b+1) if i%m}
    E=set()
    def add(u,v):
        assert u in V and v in V and u!=v
        e=tuple(sorted([u,v]));assert e not in E
        E.add(e)
    for x,y in intervals:
        assert x%m and x%m==y%m and y>=x+m
        P=list(range(x,y+1,m))
        for u,v in zip(P,P[1:]):add((1,u),(1,v))
        for u in [x,y]:add((0,u),(1,u))
    for u,v in chords:add((0,u),(0,v))
    for i in range(a,b):
        if i not in omit:add((0,i),(0,i+1))
    N=defaultdict(set)
    for u,v in E:
        def val(x):return m*x[1] if x[0]==0 else x[1]
        x,y=val(u),val(v)
        assert x!=y and (abs(x-y)==m or x==m*y or y==m*x)
        N[u].add(v);N[v].add(u)
    assert set(N)==V and all(len(N[u])==2 for u in V),(m,a,b,[(u,len(N[u])) for u in V if len(N[u])!=2][:20])
    return len(V)
def odd(m,k):
    a=2+2*m*k;b=a+2*m-1
    I=[i for i in range(a,b+1) if i%m==0]
    omit=set()
    for jj,(x,y) in enumerate([(a,I[0]-1),(I[0]+1,I[1]-1),(I[1]+1,b)]):
        # force existing edges to adjacent multiples and then pair the rest
        A=x+(jj>0);B=y-(jj<2)
        for i in range(A,B,2):
            if i-1>=a:omit.add(i-1)
            if i+1<b:omit.add(i+1)
    # At a boundary, also omit the edge from already paired left run to its forced final tooth.
    # Direct recursion in required degree provides a separate construction of edge decisions.
    e=0;omit=set()
    for i in range(a,b+1):
        e=(1 if i%m else 2)-e
        assert e in [0,1]
        if not e and i<b:omit.add(i)
    assert e==0
    return cover(m,a,b,[(i,i+m) for i in range(a,a+m) if i%m],omit=omit)
def central(m):
    a=1-m;b=m-1;e=0;omit=set()
    for i in range(a,b+1):
        e=(1 if i%m else 2)-e
        assert e in [0,1]
        if not e and i<b:omit.add(i)
    assert e==0
    return cover(m,a,b,[(r-m,r) for r in range(1,m)],omit=omit)
def even(m,a):
    assert a%m==0 and a>=m
    if m==2:
        b=2*a+5
        return cover(m,a,b,[(a+1,2*a+1),(2*a+3,b)],[(a,2*a),(a+2,2*a+4)],{a+1,2*a,2*a+3})
    B=a+m;C=a+2*m;D=m*a;E=D+m;F=D+2*m;b=F+m-1
    intervals=[]
    for r in range(1,m):
        if r<=2:intervals.extend([(a+r,B+r),(C+r,D+r),(E+r,F+r)])
        else:intervals.extend([(a+r,D+r),(E+r,F+r)])
    omit={a+1,a+2,B+1,C+1,D}
    omit|={a+r for r in range(4,m-1,2)}
    omit|={D+r for r in range(2,m-1,2)}
    omit|={E+r for r in range(1,m,2)}
    omit|={F+r for r in range(1,m-2,2)}
    return cover(m,a,b,intervals,[(a,D),(a+2,F)],omit)
if __name__=='__main__':
    cnt=vertices=0
    for m in range(2,61):
        if m%2:
            for k in [-15,-1,0,1,7]:vertices+=odd(m,k);cnt+=1
        else:
            vertices+=central(m);cnt+=1
            for j in [1,2,3,5,9]:vertices+=even(m,m*j);cnt+=1
    print('PASS',cnt,'blocks',vertices,'vertices')
