"""Exact checks for the clique-path domination series and the order drop."""
from fractions import Fraction


def multiply(a,b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out


def lift(p):
    return [p[i//2] if i%2 == 0 else 0 for i in range(2*len(p)-1)]


def gcd_degree(a,b):
    a,b = list(map(Fraction,a)),list(map(Fraction,b))
    while b:
        while len(a) >= len(b):
            ratio = a[-1]/b[-1]
            for i,c in enumerate(reversed(b)):
                a[-i-1] -= ratio*c
            while a and a[-1] == 0:
                a.pop()
        a,b = b,a
    return len(a)-1


def series(m,lim):
    fib, lucas = [1,1],[2,1]
    for _ in range(lim):
        fib.append(sum(fib[-2:]))
        lucas.append(sum(lucas[-2:]))
    V = [1]
    for j in range((m+1)//2):
        V = multiply(V,[1,(-1)**(j+1)*lucas[m-2*j],(-1)**m])
    if m%2 == 0:
        V = multiply(V,[1,-(-1)**(m//2)])
    f = [u**m for u in fib]
    U = multiply(V,f)[:len(f)]
    assert not any(U[m:])
    U = U[:m]
    b = multiply(lift(V),[1,0,1])
    c = multiply(lift(U),[1,0,0,-1,-1,1])
    for i,v in enumerate(c):
        b[i] -= v
    assert b[:4] == [0,0,0,1]
    Q = b[3:]
    P = multiply(lift(U),[1,0,1])
    assert len(Q)-1 == 2*m+1 and Q[-1]
    assert gcd_degree(P,Q) == (2 if m%4 == 0 else 0)
    terms = []
    for n in range(lim+1):
        t = P[n] if n < len(P) else 0
        terms.append(t-sum(Q[i]*terms[n-i] for i in range(1,min(n+1,len(Q)))))
    if m == 3:
        assert P == [1,0,-1,0,-3,0,-1]
        assert Q == [1,-7,-3,-5,1,3,1,1]
    return terms


def direct_masks(m,lim):
    # Actual labeled selected subsets for each layer, with a pending demand.
    full = (1 << m)-1
    states = {(0,0):1}
    out = [1]
    for _ in range(lim):
        nxt = {}
        for (previous,needed), ways in states.items():
            for mask in range(full+1):
                if needed & ~mask:
                    continue
                target = (mask,0 if mask else full ^ previous)
                nxt[target] = nxt.get(target,0) + ways
        states = nxt
        out.append(sum(ways for (prev,need),ways in states.items() if not need))
    return out


def brute(m,n):
    hood = [sum(1 << j for j in range(n*m) if
                i//m == j//m or abs(i-j) == m) for i in range(n*m)]
    return sum(all(mask & nb for nb in hood) for mask in range(1 << (m*n)))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    for m in range(1,13):
        values = series(m,40)
        if m <= 6:
            assert values == direct_masks(m,40)
            for n in range(1,min(6,14//m)+1):
                assert values[n] == brute(m,n)
        print("width",m,"minimal order",2*m+1-2*(m%4 == 0))
