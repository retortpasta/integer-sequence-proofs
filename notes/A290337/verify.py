"""A row-exchange trace certificate for minimal domination on Möbius ladders."""
from collections import Counter
from itertools import product


def legal(a,b,c,d,e):
    mask = a | (b << 2) | (c << 4) | (d << 6) | (e << 8)
    # Closed neighborhoods for the six vertices of the middle three columns.
    private = set()
    for i in range(2,8):
        hood = (1 << i) | (1 << (i^1)) | (1 << (i-2)) | (1 << (i+2))
        chosen = mask & hood
        if not chosen and i in (4,5):
            return False
        private.add(chosen)
    return all(1 << i in private for i in (4,5) if mask & (1 << i))


def quotient():
    words = list(product(range(4),repeat=4))
    index = {s:i for i,s in enumerate(words)}
    swap = [index[tuple((0,2,1,3)[a] for a in s)] for s in words]
    T = [Counter((index[s[1:]+(c,)],bin(c).count('1')) for c in range(4) if legal(*s,c))
         for s in words]
    assert sum(map(len,T)) == 433
    for size in (38,27,24):
        labels = {}
        ids = [labels.setdefault(tuple(sorted(r.items())),len(labels)) for r in T]
        assert len(labels)==size
        U = []
        P = [-1]*len(labels)
        for i,j in enumerate(ids):
            t = ids[swap[i]]
            assert P[j] in (-1,t)
            P[j] = t
        for key in labels:
            r = Counter()
            for (i,d),x in key:
                r[ids[i],d] += x
            U.append(r)
        T,swap = U,P
    return T,swap


def traces(weighted,p,y):
    T = [[(i,v*y**d) for (i,d),v in row.items()] for row in weighted]
    n = len(T)
    E,O = [0],[0]
    A = [[int(i==j) for j in range(n)] for i in range(n)]
    for k in range(n):
        A = [[sum(w*A[i][j] for i,w in row) for j in range(n)] for row in T]
        t = sum(A[i][i] for i in range(n))
        u = sum(A[i][p[i]] for i in range(n))
        assert (t+u)%2 == 0
        E.append((t+u)//2)
        O.append((t-u)//2)
    return E,O


def determinant(tr):
    q = [1]
    for k in range(1,len(tr)):
        z = -sum(tr[i]*q[k-i] for i in range(1,k+1))
        assert z%k == 0
        q.append(z//k)
    while q[-1] == 0:
        q.pop()
    return q


def mul(a,b):
    out = [0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):
            out[i+j] += v*w
    return out


def dx(p):
    return [i*c for i,c in enumerate(p)]


def direct(n,twist):
    # Label by rim rather than by rung.
    N = [{i} for i in range(2*n)]
    for i in range(2*n):
        N[i].add((i+n)%(2*n))
        if twist:
            N[i].update(((i+1)%(2*n),(i-1)%(2*n)))
        else:
            base = (i//n)*n
            N[i].update((base+(i+1)%n,base+(i-1)%n))
    hood = [sum(1 << i for i in h) for h in N]
    a = [0]*(2*n+1)
    for S in range(1 << (2*n)):
        essential = 0
        for h in hood:
            c = h & S
            if not c:
                break
            if c & (c-1)==0:
                essential |= c
        else:
            if essential == S:
                a[bin(S).count('1')] += 1
    return a


def value(p,t):
    return sum(c*t**i for i,c in enumerate(p))


def coprime(a,b):
    from fractions import Fraction
    a,b = list(map(Fraction,a)),list(map(Fraction,b))
    while b:
        while len(a)>=len(b):
            c = a[-1]/b[-1]
            for i,x in enumerate(reversed(b)):
                a[-1-i] -= c*x
            while a and a[-1]==0:
                a.pop()
        a,b = b,a
    return len(a)==1


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run without -O")
    T,p=quotient()
    brute = {(n,twist):direct(n,twist) for n in range(3,8) for twist in (0,1)}
    assert direct(1,1) == [0,2,0] and direct(2,1) == [0,4,0,0,0]
    for y in range(49):
        E,O=traces(T,p,y)
        D = [1,0,y-y*y,0,2*y**3,0,y**5]
        assert determinant(O) == (D if y else [1])
        for (n,t),a in brute.items():
            assert E[n]+(-1)**t*O[n] == value(a,y)
        if y == 1:
            R = [1,0,-1,-3,-4,-4,-1,-2,-3,-5,-4,-2]
            assert determinant(E)==mul([1,-2,1],R)
            B = mul([1,-1],mul(R,D))
            a = mul(mul([1,-1],R),dx(D))
            b = mul(mul([1,-1],D),dx(R))
            C = [u-v+2*w for u,v,w in zip(a,b,[0]+mul(R,D))]
            assert C == [0,2,2,5,9,-8,-20,-4,-4,0,-40,-26,-26,14,-22,-33,-45,-14,-14]
            assert B == [1,-1,-1,-2,1,-2,2,-6,-4,-4,6,0,3,-5,1,2,5,2,2]
            assert coprime(B,C)
            assert [e-o for e,o in zip(E,O)][1:9]==[2,4,11,28,37,67,149,284]
    print("A290337 verified: order 18, equality for odd lengths by size.")
