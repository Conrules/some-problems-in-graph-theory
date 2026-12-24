from audit import partitions,valid,criterion
from itertools import combinations
count=0
for h in range(3,6):
 for k in range(h,6):
  for L in (1,2):
    n=h+k+L
    E=set(combinations(range(h),2))|set(combinations(range(h,h+k),2))
    if L==1:
      E|={(x,h+k) for x in (0,1,h,h+1)}
    else:
      E|={(x,z) for x in (0,h) for z in (h+k,h+k+1)}
      E.add((h+k,h+k+1))
    assert criterion(n,E)
    assert any(valid(E,col) for col in partitions(n,1))
    assert not any(valid(E,col) for col in partitions(n,2))
    for edge in E:
        F=E-{edge}
        assert not criterion(n,F)
        assert any(valid(F,col) for col in partitions(n,2))
        if n<=10:assert not any(valid(F,col) for col in partitions(n,3))
        count+=1
    print(h,k,L,n,'PASS',len(E),flush=True)
print('PASS D4 total edge deletions',count)
