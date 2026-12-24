from collections import Counter

def wheel(h):
    w=[]; lo=0; hi=h-3
    while lo<=hi:
        w.append(lo); lo+=1
        if lo<=hi:
            w.append(hi); hi-=1
    a=[4]+[8*h+8*v for v in w]+[3]
    rim=[2]+a+[-x for x in a[::-1]]
    assert len(rim)==2*h+1 and len(set(rim+[0]))==2*h+2
    labels=Counter(abs(x) for x in rim)
    labels.update(abs(rim[i]-rim[(i+1)%len(rim)]) for i in range(len(rim)))
    assert len(labels)==2*h+1 and set(labels.values())=={2}, h
    return max(rim)-min(rim)
for h in range(2,501):
    assert wheel(h)<32*h
print("PASS: all odd rim orders 5..1001, every edge difference exactly twice, span<32h")
for h in range(2,501):
    p=[]; lo=0; hi=h-1
    while lo<=hi:
        p.append(lo); lo+=1
        if lo<=hi:
            p.append(hi); hi-=1
    a=[2*h+x for x in p]
    rim=a+[-x for x in a]
    labels=Counter(abs(x) for x in rim)
    labels.update(abs(rim[i]-rim[(i+1)%len(rim)]) for i in range(len(rim)))
    assert len(labels)==2*h and set(labels.values())=={2},h
print("PASS: all even rim orders 4..1000, every difference exactly twice")
