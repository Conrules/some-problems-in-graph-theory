from itertools import combinations
def check(V, edge, pars):
    N={x:{y for y in V if x!=y and edge(x,y)} for x in V}
    n,k,l,m=pars
    assert len(V)==n and all(len(N[x])==k for x in V)
    for x,y in combinations(V,2):
        assert (y in N[x])==(x in N[y])
        assert len(N[x]&N[y])==(l if y in N[x] else m)
    for x in V:
        groups={}
        for y in V:
            if y==x or y in N[x]: continue
            c=frozenset(N[x]&N[y])
            for z in groups.get(c,[]):
                if z in N[y]: return (x,y,z,c)
            groups.setdefault(c,[]).append(y)
    return None
def triangular(n,change=False):
    V=list(combinations(range(n),2))
    S={(0,1),(2,3),(4,5),(6,7)} if change else set()
    return V,lambda x,y: bool(set(x)&set(y))^((x in S)!=(y in S))
def rook(q):
    return [(i,j) for i in range(q) for j in range(q)],lambda x,y:x[0]==y[0] or x[1]==y[1]
def shrikhande():
    return [(i,j) for i in range(4) for j in range(4)],lambda x,y:tuple((a-b)%4 for a,b in zip(x,y)) in {(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}
def clebsch_complement():
    return [i for i in range(32) if i.bit_count()%2==0],lambda x,y:(x^y).bit_count()==2
def schlafli():
    V=[('a',i) for i in range(6)]+[('b',i) for i in range(6)]+[('c',i,j) for i,j in combinations(range(6),2)]
    def intersect(x,y):
        if x[0]>y[0]: x,y=y,x
        if x[0]==y[0]=='c': return not bool(set(x[1:])&set(y[1:]))
        if x[0]==y[0]: return False
        if y[0]=='c': return x[1] in y[1:]
        return x[1]!=y[1]
    return V,lambda x,y:not intersect(x,y)
cases=[('T6',triangular(6),(15,8,4,4)),('Clebsch complement',clebsch_complement(),(16,10,6,6)),('L2(4)',rook(4),(16,6,2,2)),('Shrikhande',shrikhande(),(16,6,2,2)),('T7',triangular(7),(21,10,5,4)),('L2(5)',rook(5),(25,8,3,2)),('Schlafli',schlafli(),(27,16,10,8))]
for name,(V,E),params in cases:
    assert check(V,E,params) is None,name
    print(name,'nonabnormal',params)
V,E=triangular(8,True)
z=check(V,E,(28,12,6,4))
assert z is not None
x,y,z0,c=z
print('Chang example',x,y,z0,sorted(c))
assert x==(0,1) and {y,z0}=={(0,2),(1,2)}
