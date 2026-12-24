"""Count colorings with zero or one monochromatic edge in the graph on 33 vertices."""
from collections import Counter
groups = [(0,1,2),(5,3,4),(6,8,7),(11,9,10),(12,14,13)]
keep = ['12','123','3','13','12']
core = [(x,y) for i,X in enumerate(groups) for j,x in enumerate(X)
        for k,y in enumerate(groups[(i+1)%5]) if j!=k or str(j+1) in keep[i]]
spokes = list(enumerate([0,1,0,2,4,5,3,6,7,8,11,10,9,13,12,9,7,14],15))
rows = [(15,16,17,18,22,23,24,15),(15,27,26,25,18),(27,19,20,21,30,25),
        (19,32,28,24),(22,31,29,32)]
outer = [(a,b) for row in rows for a,b in zip(row,row[1:])]
edges = core+spokes+outer
assert len(set(frozenset(e) for e in edges))==80
adj = [{} for _ in range(33)]
for i,(u,v) in enumerate(edges):
    adj[u][v]=adj[v][u]=i
def count_conflicts():
    out = Counter()
    col = [-1]*33
    def visit(rem,defect):
        if not rem:
            out[defect]+=1
            return
        u=max(rem,key=lambda v:(len({col[w] for w in adj[v] if col[w]>=0}),len(adj[v]),-v))
        rest = rem-{u}
        counts=[[] for _ in range(3)]
        for v,i in adj[u].items():
            if col[v]>=0:
                counts[col[v]].append(i)
        for c,e in enumerate(counts):
            if e and (defect!=-1 or len(e)>1):
                continue
            col[u]=c
            visit(rest,e[0] if e else defect)
            col[u]=-1
    col[0]=0
    visit(set(range(1,33)),-1)
    print('Proper colorings:',out[-1]*3)
    assert out[-1]==0
    i=0
    for part in (core,spokes,outer):
        counts=[out[j]*3 for j in range(i,i+len(part))]
        print(len(part),min(counts),max(counts),sum(counts),counts)
        assert min(counts)>0
        i+=len(part)
    print('Total:',3*sum(out.values()))
if __name__=='__main__':
    count_conflicts()
