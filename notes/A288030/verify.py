"""Minimal grid edge covers. Only integer arithmetic and Python's standard library."""
from collections import Counter
from itertools import product
from math import isqrt

P = [1,-2,-3,-21,12,5,43,-16,-30,-34,42,-5,5,-3,-1,-1]
Q = [1,-3,-6,-35,7,-15,55,-31,-36,-36,124,0,8,-32,-1,-9,2,2,1]


def canonical(s):
    return min(s, s[::-1])


def transfer(k):
    states = [s for s in product(range(3), repeat=k) if s == canonical(s)]
    index = {s: i for i, s in enumerate(states)}
    patterns = []
    for vertical in product((0,1), repeat=k-1):
        vertical = (0,) + vertical + (0,)
        for horiz in product((0,1), repeat=k):
            d = [vertical[i]+vertical[i+1]+horiz[i] for i in range(k)]
            patterns.append((vertical, horiz, d))
    ans = []
    for s in states:
        row = Counter()
        for v, h, base in patterns:
            d = [x + (y != 0) for x,y in zip(base,s)]
            if 0 in d or any(x > 1 and y == 2 for x,y in zip(d,s)):
                continue
            if any(v[i] and d[i-1] > 1 and d[i] > 1 for i in range(1,k)):
                continue
            t = tuple(min(x,2) if edge else 0 for x,edge in zip(d,h))
            row[index[canonical(t)]] += 1
        ans.append(list(row.items()))
    return ans


def prefix(T, n, mod=None):
    v = [1]+[0]*(len(T)-1)
    for _ in range(n):
        yield v[0]
        v = [sum(c*v[i] for i,c in row) for row in T]
        if mod:
            v = [x % mod for x in v]


def hankel_det(a, d, p):
    # Shift by one to certify eventual order, independent of the empty case.
    R = [a[i+1:i+d+1] for i in range(d)]
    det = 1
    for i in range(d):
        j = next(j for j in range(i,d) if R[j][i])
        if i != j:
            R[i], R[j] = R[j], R[i]
            det = -det
        pivot = R[i][i]
        det = (det * pivot) % p
        inv = pow(pivot,-1,p)
        tail = R[i][i+1:]
        for j in range(i+1,d):
            if R[j][i]:
                f = R[j][i]*inv % p
                R[j][i+1:] = [(x-f*y) % p for x,y in zip(R[j][i+1:],tail)]
    return det


def direct(k,n):
    edges = [(i,j) for i in range(n*k) for j in range(i+1,n*k)
             if abs(i//k-j//k)+abs(i%k-j%k) == 1]
    total = 0
    for mask in range(1 << len(edges)):
        degree = [0]*(n*k)
        chosen = [e for i,e in enumerate(edges) if mask >> i & 1]
        for u,v in chosen:
            degree[u] += 1
            degree[v] += 1
        total += 0 not in degree and all(min(degree[u],degree[v]) == 1
                                        for u,v in chosen)
    return total


def main():
    p = 1009
    assert all(p % i for i in range(2,isqrt(p)+1))
    for k in range(1,7):
        T = transfer(k)
        d = (3**k+3**((k+1)//2))//2
        assert len(T) == d
        a = list(prefix(T,2*d+1,p))
        det = hankel_det(a,d,p)
        assert det
        print(k,d,det)
        if k == 3:
            b = list(prefix(T,2*d))
            assert b[:4] == [direct(k,n) for n in range(4)]
            assert [sum(c*b[i-j] for j,c in enumerate(Q) if j <= i)
                    for i in range(len(b))] == P+[0]*(len(b)-len(P))
            print("A288030 exact recurrence and series verified")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    main()
