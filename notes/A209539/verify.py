"""A209539. Factorization, independent permanent and marked-bridge checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations

MOVES = ((0,0),(-2,1),(1,2),(2,-1),(-1,-2))
COLUMN = (1,3,0,2)

def cells(a):
    return [(a+i,c) for i,c in enumerate(COLUMN)]

def valid(p,q):
    return (q[0]-p[0],q[1]-p[1]) in MOVES

def small(p):
    return sum(all(valid(src,dst) for src,dst in zip(p,q)) for q in permutations(p))

def permanent(n,required=()):
    # Independent row-by-row assignment to distinct targets. Forget a row
    # after the last source that can reach it. Bit positions are absolute.
    index = {(r,c):4*r+c for r in range(n) for c in range(4)}
    forced = {}
    for a in required:
        p,q = cells(a)[-1],cells(a+5)[0]
        forced[p],forced[q] = q,p
    dp = {0:1}
    for r in range(n):
        for c in range(4):
            p = (r,c)
            targets = [(r+i,c+j) for i,j in MOVES if (r+i,c+j) in index]
            if p in forced:
                assert forced[p] in targets
                targets = [forced[p]]
            nxt = Counter()
            for mask,ways in dp.items():
                for q in targets:
                    bit = 1 << index[q]
                    if not mask & bit:
                        nxt[mask|bit] += ways
            dp = nxt
        if r >= 2:
            prefix = (1 << (4*(r-1))) - 1
            dp = {k:v for k,v in dp.items() if (k & prefix) == prefix}
    return dp[(1 << (4*n))-1]

def main():
    block = cells(0)
    for i,j in permutations(range(4),2):
        assert valid(block[i],block[j]) == (abs(i-j) in (1,2) and {i,j} != {1,2})
    for t,p in enumerate(block):
        others = {(p[0]+i,p[1]+j) for i,j in MOVES if 0<=p[1]+j<4}-set(block)
        assert others == ({cells(-5)[3]} if t==0 else {cells(5)[0]} if t==3 else set())
    assert small(block[1:3]) == 1
    for m,base in enumerate((1,2,3,9),1):
        assert small(block[:m]) == small(block[-m:]) == base
        assert small(block[1:m]) == small(block[4-m:3]) == (3 if m==4 else 1)
    counts = [permanent(n) for n in range(1,13)]
    assert counts[:5] == [1,4,72,729,6480]
    for n in range(6,13):
        product = 36*9**(n-3)*(1+F(1,3))**2*(1+F(1,6))**2*(1+F(1,9))**(n-6)
        assert product == counts[n-1] == 63504*10**(n-6)
    # Two successive bridges touching the same full block.
    assert permanent(9,(-3,2))*4*7 == counts[8]
    print("A209539 verified through n=12:", counts)

if __name__=="__main__":
    main()
