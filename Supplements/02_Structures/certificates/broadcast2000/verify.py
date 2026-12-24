#!/usr/bin/env python3
import json, sys, math
from pathlib import Path
for file in sys.argv[1:] or ['O6.json','O7.json']:
    data=json.loads(Path(file).read_text())
    k=data['k'];n=2*k+1
    V={x for x in range(1<<n) if x.bit_count()==k}
    assert data['root'] in V
    A={data['root']}
    for t,round in enumerate(data['rounds'],1):
        used=set();B=set()
        for u,v in round:
            assert u in A and v in V-A and u not in used and v not in used
            assert u&v==0
            used.update((u,v));B.add(v)
        A|=B
        print(file,t,len(round),len(A))
    assert A==V
    assert len(data['rounds'])==(len(V)-1).bit_length()
    print('EXACT',file,len(V),len(data['rounds']))
