"""Construct a near-interval edge coloring of a finite simple outerplane graph.
Python 3.10+. Input via a JSON file: {"n":..., "edges":[[0,1],...], "root":0}.
Vertices 0,...,n-1 must be cyclically ordered on the outside in every block.
The names of the two types match the accompanying paper.
"""
from collections import defaultdict
from itertools import product
import json
import sys

P = "AA AB BC BD Aa Ab Bb Cd".split()
Q = "AA AB BB BD Ab Ad Bb Bd".split()


def transforms(ab):
    for rev, neg in product([False, True], repeat=2):
        t = ab[::-1] if rev else ab
        yield (t.swapcase() if neg else t), rev, neg


table = {}
for family, pairs in [('P', P), ('Q', Q)]:
    for w in pairs:
        for pair, rev, neg in transforms(w):
            table[family, pair] = w, rev, neg


def base(rule, s, ty):
    """Each token is (left letter, offset, right letter)."""
    if rule == 'T':
        if s == 'BC':
            if ty[1] == 'P':
                return 'B1A c-1D'
            if ty[0] == 'P':
                return 'B1C a-1D'
            return 'B1B b-1D'
        if s == 'Ab':
            return 'A1A c-1b' if ty[1] == 'P' else 'A1B b-1b'
        if s == 'Bb':
            if ty[1] == 'P':
                return 'B1A c-1b'
            if ty[0] == 'P':
                return 'B1C a-1b'
            return 'B1B b-1b'
        return {'AA': 'A1b A2B', 'AB': 'B2A b1B', 'BD': 'B1b A2B',
                'Aa': 'A1B b-1a', 'Cd': 'D-1B a-2b'}[s]
    if rule == 'S':
        x, y = s
        if s in ('AA', 'AB', 'BB'):
            # Use the three-side replacement at color 1.
            tokens = base('R', s, ty).split()
            return ' '.join(t[0]+str(1+int(t[1:-1]))+t[-1] for t in tokens)
        if s == 'BD':
            return 'B1b B3A b2B'
        if y == 'b':
            return x+'1A b0B a-1b'
        assert y == 'd'
        return x+('1A b0A c-2b' if ty[2] == 'P' else '1A b0B b-2b')
    assert rule == 'R'
    x, y = s
    if y in 'AbD':
        return x+'0A b-1a B0'+y
    assert y in 'Bd'
    return x+'0b A1A b0'+y


def parts(rule, pair, ty):
    family = 'P' if rule == 'T' else 'Q'
    w, rev, neg = table[family, pair]
    raw = base(rule, w, ty[::-1] if rev else ty)
    a = [(x[0]+x[-1], int(x[1:-1])) for x in raw.split()]
    if rev:
        a = [(x[::-1], t) for x, t in a[::-1]]
    return [(x.swapcase(), -t) for x, t in a] if neg else a


def edge(x, y):
    return (x, y) if x < y else (y, x)


def blocks(n, edges):
    """Iterative block decomposition. A bridge gives a two-vertex block."""
    adj = [[] for _ in range(n)]
    for u, v in sorted(edges):
        adj[u].append(v)
        adj[v].append(u)
    disc = [-1]*n
    low = [-1]*n
    parent = [-1]*n
    count = 0
    back = []
    for r in range(n):
        if disc[r] != -1:
            continue
        disc[r] = low[r] = count
        count += 1
        dfs = [(r, iter(adj[r]))]
        while dfs:
            v, it = dfs[-1]
            w = next(it, None)
            if w is None:
                dfs.pop()
                u = parent[v]
                if u != -1:
                    low[u] = min(low[u], low[v])
                    if low[v] >= disc[u]:
                        b = []
                        while True:
                            f = back.pop()
                            b.append(f)
                            if f == (u, v):
                                break
                        yield b
            elif disc[w] < 0:
                parent[w] = v
                back.append((v, w))
                disc[w] = low[w] = count
                count += 1
                dfs.append((w, iter(adj[w])))
            elif w != parent[v] and disc[w] < disc[v]:
                low[v] = min(low[v], disc[w])
                back.append((v, w))
        assert not back


def parse(vs, edges):
    """vs gives the cyclic order starting at the chosen vertex.
    The linear-size tree stores virtual R nodes without a base edge.
    """
    idx = {v: i for i, v in enumerate(vs)}
    seq = sorted((max(idx[x], idx[y]), -min(idx[x], idx[y])) for x, y in edges)
    # node: rule, type, edge (or None), ordered children
    nodes, stack = [], []
    for j, minus_i in seq:
        i = -minus_i
        e = edge(vs[i], vs[j])
        if i+1 == j:
            nodes.append(('E', 'Q', e, ()))
        else:
            children, t = [], j
            while t > i:
                if not stack:
                    raise ValueError('invalid cyclic order or missing side')
                start, end, node = stack.pop()
                if end != t:
                    raise ValueError('discontinuous boundary path')
                children.append(node)
                t = start
            if t != i or len(children) < 2:
                raise ValueError('crossing chords or repeated edge')
            # children are held from last to first
            while len(children) > 3:
                triple = tuple(children.pop() for _ in range(3))
                nodes.append(('R', 'Q', None, triple))
                children.append(len(nodes)-1)
            rule, family = ('T', 'P') if len(children) == 2 else ('S', 'Q')
            nodes.append((rule, family, e, tuple(children[::-1])))
        stack.append((i, j, len(nodes)-1))
    if len(stack) != 1 or stack[0][:2] != (0, len(vs)-1):
        raise ValueError('the block has no spanning polygon in this order')
    return nodes


def execute(nodes, pair='BA', start=0):
    colors = {}
    todo = [(len(nodes)-1, pair, start)]
    while todo:
        i, ab, base_color = todo.pop()
        rule, family, e, children = nodes[i]
        assert (family, ab) in table
        if e is not None:
            assert e not in colors
            colors[e] = base_color
        if rule == 'E':
            continue
        ty = ''.join(nodes[j][1] for j in children)
        steps = parts(rule, ab, ty)
        assert len(children) == len(steps)
        for j, (x, delta) in zip(children, steps):
            todo.append((j, x, base_color+delta))
    return colors


def validate(n, edges, colors, root=0):
    """The final test uses only the graph, its colors and the designated vertex."""
    assert set(edges) == colors.keys()
    palettes = [[] for _ in range(n)]
    for (u, v), c in colors.items():
        assert type(c) is int
        palettes[u].append(c)
        palettes[v].append(c)
    for i, palette in enumerate(palettes):
        if not palette:
            continue
        assert len(set(palette)) == len(palette)
        assert max(palette)-min(palette) <= len(palette)-(i == root)
    return palettes


def color(n, edges, root=0, marked=None):
    """Return an edge->positive integer dictionary. If marked is an edge, both ends have intervals. Otherwise root has an interval."""
    if n == 0 and not edges and marked is None:
        return {}
    if not 0 <= root < n:
        raise ValueError('invalid root')
    E = {edge(x, y) for x, y in edges}
    if len(E) != len(edges) or any(not (0 <= a < b < n) for a, b in E):
        raise ValueError('a simple graph on 0,...,n-1 is required')
    inc = defaultdict(list)
    info = []
    for block in blocks(n, E):
        vertices = sorted(set(u for e in block for u in e))
        i = len(info)
        info.append((vertices, block))
        for v in vertices:
            inc[v].append(i)
    used = set()
    result, high = {}, {}
    def attach(colors):
        for (u, v), c in colors.items():
            for w in [u, v]:
                high[w] = max(c, high.get(w, c))
        result.update(colors)

    starts = []
    if marked is not None:
        e = edge(*marked)
        if e not in E:
            raise ValueError('marked edge is absent')
        host = next(k for k in inc[e[0]] if any(edge(*f) == e for f in info[k][1]))
        used.add(host)
        vs, block = info[host]
        i, j = map(vs.index, e)
        for part in [vs[i:j+1], vs[j:]+vs[:i+1]]:
            allowed = set(part)
            es = [(a,b) for a,b in block if a in allowed and b in allowed]
            attach(execute(parse(part, es), 'Bb', 0))
        starts = vs
    for first in starts+[root]+list(range(n)):
        todo = [first]
        while todo:
            x = todo.pop()
            for i in inc[x]:
                if i in used:
                    continue
                used.add(i)
                vs, block = info[i]
                t = vs.index(x)
                nodes = parse(vs[t:]+vs[:t], block)
                current = execute(nodes, 'BA', high.get(x, -1)+1)
                attach(current)
                todo.extend(v for v in vs if v != x)
    # Increasing compression can only reduce gaps.
    rank = {c: i+1 for i, c in enumerate(sorted(set(result.values())))}
    result = {e: rank[c] for e, c in result.items()}
    for v in (marked if marked is not None else [root]):
        validate(n, E, result, v)
    return result


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('usage: python outer_interval.py example.json')
    with open(sys.argv[1], encoding='utf-8') as f:
        args = json.load(f)
    colored = color(**args)
    print(json.dumps([[x, y, c] for (x, y), c in sorted(colored.items())]))

