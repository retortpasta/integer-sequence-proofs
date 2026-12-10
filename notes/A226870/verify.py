"""Exact determinant-output enumeration. Use Python 3.9+ without -O."""
from collections import defaultdict
from functools import cache
from itertools import product
from math import comb


def label(u, v):
    return tuple(a*d - b*c for a, b, c, d in zip(u, u[1:], v, v[1:]))


def brute(k, n):
    outputs = set()
    for flat in product((0, 1), repeat=(n+1)*(k+1)):
        rows = [flat[i:i+k+1] for i in range(0, len(flat), k+1)]
        cols = list(zip(*rows))
        if rows == sorted(rows) and cols == sorted(cols):
            outputs.add(tuple(label(u, v) for u, v in zip(rows, rows[1:])))
    return len(outputs)


def automaton(k):
    words = list(product((0, 1), repeat=k+1))

    def mask(w, d):
        return sum(1 << i for i in range(k) if w[i+1] - w[i] == d)

    asc = [mask(w, 1) for w in words]
    desc = [mask(w, -1) for w in words]
    start = frozenset((i, asc[i]) for i, d in enumerate(desc) if d == 0)

    @cache
    def edges(i, s):
        return [(label(words[i], words[j]), (j, s | asc[j]))
                for j in range(i, len(words)) if not desc[j] & ~s]

    states = [start]
    index = {start: 0}
    graph = []
    zero = (0,) * k
    for pos, state in enumerate(states):
        targets = defaultdict(set)
        for i, s in state:
            for symbol, target in edges(i, s):
                targets[symbol].add(target)
        outgoing = []
        for symbol, options in targets.items():
            nxt = frozenset(options)
            if nxt not in index:
                index[nxt] = len(states)
                states.append(nxt)
            j = index[nxt]
            if j == pos:
                assert symbol == zero
            outgoing.append(j)  # preserve multiplicities for distinct symbols
        graph.append(outgoing)
    return graph


def certificate(k):
    graph = automaton(k)

    @cache
    def height(i):
        # Any nontrivial cycle would prevent this recursion from terminating.
        return 1 + max((height(j) for j in graph[i] if j != i), default=0)

    longest = height(0)
    assert all(i == j or height(i) > height(j)
               for i, row in enumerate(graph) for j in row)
    d = 3 * 2**(k-1)
    # With r=d-1, (1-x)^d F has degree at most longest + r.
    v = [1] * len(graph)
    vals = [1]
    for _ in range(longest + d - 1):
        v = [sum(v[j] for j in row) for row in graph]
        vals.append(v[0])
    for n in range(1, min(5, 16//(k+1))):
        assert vals[n] == brute(k, n)
    p = [sum((-1)**i * comb(d, i) * vals[n-i] for i in range(min(d, n)+1))
         for n in range(len(vals))]
    while p[-1] == 0:
        p.pop()
    assert sum(p) == (1 if k == 1 else 6**(2**(k-2))//2)
    return (len(graph), sum(map(len, graph)), longest, len(p)-1, p[-1], sum(p))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Please run without -O')
    expected = [(3, 5, 3, 2, 1, 1), (15, 40, 7, 5, 2, 3),
                (77, 386, 15, 13, -1, 18), (471, 5077, 31, 29, -1, 648),
                (3962, 104564, 68, 61, -1, 839808)]
    for k, target in enumerate(expected, 1):
        result = certificate(k)
        assert result == target, (k, result)
        print('A226870 OK', k, result)
