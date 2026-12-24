"""Audits for the tables and the output colorings. Run with assertions enabled."""
from functools import lru_cache
from itertools import product
from collections import Counter
from math import comb
from outer_interval import color, validate, parts, parse, execute, edge, table

# Independently specified signs and unordered pairs for the two families.
TYPES = {
    'P': {'A':'ABab', 'B':'ACDab', 'C':'Bd', 'D':'Bc'},
    'Q': {'A':'ABbd', 'B':'ABDabd', 'C':'', 'D':'Bab'},
}
def fits(kind, pair):
    x,y = pair
    if x.islower():
        x, y = x.upper(), y.swapcase()
    return y in TYPES[kind][x]


def step(x, t, y):
    if x.islower():
        x, t, y = x.upper(), -t, y.swapcase()
    return (t,y) in {
        'A': {(1,'A'), (2,'B')}, 'B': {(1,'B')},
        'C': {(-1,'D')}, 'D': {(2,'B')}
    }[x]


def check_rules():
    total = Counter()
    for a, b in product('ABCDabcd', repeat=2):
        for rule, typ, length in [('T','P',2), ('S','Q',3), ('R','Q',3)]:
            assert fits(typ, a+b) == ((typ, a+b) in table)
            if not fits(typ, a+b):
                continue
            for word in product('PQ', repeat=length):
                data = parts(rule, a+b, ''.join(word))
                assert len(data) == length
                for k, (pair, _) in zip(word, data):
                    assert fits(k, pair), (rule, a+b, word, data)
                if rule == 'R':
                    assert data[0][1] == data[-1][1] == 0
                    assert data[0][0][0] == a and data[-1][0][1] == b
                else:
                    assert step(a, data[0][1], data[0][0][0])
                    assert step(b, data[-1][1], data[-1][0][1])
                for (x, i), (y, j) in zip(data, data[1:]):
                    pair = x[1]+y[0] if i < j else y[0]+x[1]
                    assert (abs(i-j), pair) in {
                        (1,'aB'), (1,'bA'), (2,'bB'), (2,'aC'), (2,'cA')
                    }, (word, data)
                total[rule] += 1
    print('signed local table tests', dict(total), flush=True)


@lru_cache(None)
def polygons(a, b):
    """Every dissection of a,...,b, including the base ab.
    The root face cuts [a,b] at an arbitrary nonempty set of breakpoints.
    """
    if b == a+1:
        return [((a,b),)]
    pairs = []
    for mask in range(1, 1 << (b-a-1)):
        faces = [a]+[i for i in range(a+1,b) if mask >> (i-a-1) & 1]+[b]
        for sides in product(*(polygons(i,j) for i,j in zip(faces,faces[1:]))):
            pairs.append(((a,b),)+sum(sides, ()))
    return pairs


def profile_ok(li, letter):
    if letter.islower():
        li = [-x for x in li]
    k = len(li)
    if letter.upper() == 'A':
        return all(t-s in [1,2] for s,t in zip([0]+li,li)) and (not li or li[-1] <= k+1)
    if letter.upper() == 'B':
        return li == list(range(1,k+1))
    if letter.upper() == 'C':
        return li == [-1]+list(range(1,k))
    return li == list(range(2,k+2))


def dissection_test(nmax=11):
    total = variants = 0
    for n in range(2,nmax+1):
        shapes = polygons(0,n-1)
        # Kirkman-Cayley formula by number of diagonals.
        expected = {n+d: comb(n-3,d)*comb(n+d-1,d)//(d+1) for d in range(n-2)}
        if n == 2:
            expected = {1:1}
        assert Counter(map(len,shapes)) == expected
        assert len(set(tuple(sorted(s)) for s in shapes)) == len(shapes)
        for E in shapes:
            nodes = parse(list(range(n)),E)
            family = nodes[-1][1]
            kinds = [x for h,x in table if h == family] if n <= 8 else ['BA']
            for pair in kinds:
                C = execute(nodes,pair,0)
                assert C[(0,n-1)] == 0
                assert C.keys() == set(E)
                for v in range(1,n-1):
                    li = [c for e,c in C.items() if v in e]
                    assert len(li) == len(set(li)) and max(li)-min(li) <= len(li)
                one = [C[0,x] for x in range(n-2,0,-1) if (0,x) in C]
                two = [C[x,n-1] for x in range(1,n-1) if (x,n-1) in C]
                assert profile_ok(one,pair[0]) and profile_ok(two,pair[1])
                variants += 1
            total += 1
        print('vertices', n, 'dissections', len(shapes), 'cumulative uses', variants, flush=True)
    print('total polygon shapes', total, 'total colored', variants, flush=True)
    polygons.cache_clear()


def blocked_test():
    count=marked_total=0
    # Every noncrossing labeled edge subset in a circle, including disconnected graphs.
    for n in range(1,8):
        edges = [(i,j) for i in range(n) for j in range(i+1,n)]
        def subsets(k, chosen):
            if k == len(edges):
                yield chosen
                return
            yield from subsets(k+1, chosen)
            i,j=edges[k]
            if not any(a<i<b<j or i<a<j<b for a,b in chosen):
                yield from subsets(k+1, chosen+[(i,j)])
        num = 0
        for E in subsets(0,[]):
            r = num % n
            C = color(n,E,r)
            validate(n,E,C,r)
            assert set(C.values()) == set(range(1,len(set(C.values()))+1))
            for e in E if n <= 6 else E[:1]:
                D = color(n,E,marked=e)
                validate(n,E,D,e[0])
                validate(n,E,D,e[1])
                marked_total += 1
            num += 1
        print('outerplane subsets, n =', n, 'count', num, flush=True)
        count += num
    print('total noncrossing edge subsets',count,flush=True)
    print('prescribed-edge tests',marked_total,flush=True)
    for family in ['fan','cycle','bouquet','chain']:
        n = 20001
        if family in ['fan','cycle']:
            E = [(0,n-1)]+[(i,i+1) for i in range(n-1)]
            if family == 'fan':
                E += [(0,j) for j in range(2,n-1)]
        else:
            E = []
            for i in range(0,n-1,2):
                a = 0 if family=='bouquet' else i
                E += [(a,i+1),(a,i+2),(i+1,i+2)]
        C=color(n,E,0)
        S=validate(n,E,C)
        print(family, n, len(E), 'maximum degree',max(map(len,S)),
              'colors',max(C.values()), 'max gaps',max(max(s)-min(s)+1-len(s) for s in S), flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('assertions must be enabled')
    check_rules()
    dissection_test()
    blocked_test()
    print('PASS')

