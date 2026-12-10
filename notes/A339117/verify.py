"""Planar dual certificate for simple cycles in P_5 x P_n."""
from collections import Counter
from itertools import product


def step(old, bits):
    h = len(old)
    anchor = 2*h
    par = list(range(anchor+1))

    def find(i):
        while par[i] != i:
            i = par[i]
        return i

    def union(i,j):
        par[find(i)] = find(j)

    for i,s in enumerate(old):
        if s == 0:
            union(i,anchor)
        else:
            union(i,old.index(s))
        if (s>0) == bits[i]:
            union(i,h+i)
        if i and bits[i] == bits[i-1]:
            union(h+i,h+i-1)
        if i in (0,h-1) and not bits[i]:
            union(h+i,anchor)
    live = {find(i) for i in range(h,anchor+1)}
    if any(find(i) not in live for i in range(h)):
        return None
    labels = {find(anchor):0}
    return tuple((1 if bits[i] else -1)*labels.setdefault(find(h+i),len(labels))
                 for i in range(h))


def transfer(h):
    states = [(0,)*h]
    index = {states[0]:0}
    T = []
    for state in states:
        row = Counter()
        for bits in product((0,1),repeat=h):
            if not any(bits):
                continue
            nxt = step(state,bits)
            if nxt is not None:
                if nxt not in index:
                    index[nxt] = len(states)
                    states.append(nxt)
                row[index[nxt]] += 1
        T.append(row)
    terminal = {i for i,s in enumerate(states) if len({t for t in s if t>0})==1}
    return T,terminal


D = [1,-13,45,-66,17,209,-151,-140,112,48,-50,-28]
N = [10,-42,149,-300,-393,693,230,-473,-72,202,84]


def direct(n):
    """Enumerate vertex cycles from their least label, counting both directions."""
    neighbors = [{j for j in range(5*n)
                  if abs(i%5-j%5)+abs(i//5-j//5)==1} for i in range(5*n)]
    def extend(first,last,seen):
        total = int(first in neighbors[last] and len(seen)>=3)
        for j in neighbors[last]-seen:
            if j > first:
                total += extend(first,j,seen | {j})
        return total
    raw = sum(extend(i,i,{i}) for i in range(5*n))
    assert raw%2==0
    return raw//2


def irreducible():
    # D is the descending coefficient list of the reciprocal polynomial f.
    p = 43
    m = len(D)-1
    assert m == 11
    assert all(sum(c*pow(a,m-i,p) for i,c in enumerate(D))%p for a in range(p))

    def mul(u,v):
        w = [0]*(2*m-1)
        for i,x in enumerate(u):
            for j,y in enumerate(v):
                w[i+j] += x*y
        while len(w)>m:
            a=w.pop()%p
            for i,b in enumerate(D[1:]):
                w[-1-i] -= a*b
        return [t%p for t in w]

    X = [0,1]+[0]*(m-2)
    r = [1]+[0]*(m-1)
    base = X
    k = p**m
    while k:
        if k%2:
            r = mul(r,base)
        base = mul(base,base)
        k //= 2
    assert r == X


def spectral_bounds(T,F):
    live = set(F)
    while True:
        new = live | {i for i,row in enumerate(T) if set(row)&live}
        if new == live:
            break
        live = new
    live.remove(0)
    assert len(live)==20
    paths = {i:{i} for i in live}
    for _ in range(3):
        paths = {i:{k for j in paths[i] for k in T[j] if k in live} for i in live}
    assert all(s == live for s in paths.values())
    def advance(v):
        return {i:sum(c*v[j] for j,c in T[i].items() if j in live) for i in live}
    v = {i:1 for i in live}
    for _ in range(80):
        v=advance(v)
    u=advance(v)
    lo = 859721825546174202094788661837449
    assert all(lo*v[i] < 10**32*u[i] < (lo+1)*v[i] for i in live)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    T,F=transfer(4)
    assert (len(T),len(F),sum(map(len,T))) == (26,15,198)
    v = [0]*len(T)
    for i,c in enumerate(D):
        v = [sum(w*v[j] for j,w in row.items())+c*(s in F)
             for s,row in enumerate(T)]
        assert v[0] == ([0]+N)[i]
    assert v == [84]+[0]*25 and all(0 not in row for row in T)
    assert sum(N)==88
    irreducible()
    spectral_bounds(T,F)
    a=[]
    for n in range(5):
        a.append((N[n-2] if n>=2 else 0) -
                 sum(D[j]*a[n-j] for j in range(1,n+1)))
    for n in range(1,5):
        assert direct(n) == sum((n-j+1)*a[j] for j in range(2,n+1))
    print("A339117 verified: minimum order 13, growth degree 11, 32-digit interval")
