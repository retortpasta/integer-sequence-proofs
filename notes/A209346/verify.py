"""Burnside and direct bracelet enumeration for A209346, Python 3.9+."""
from itertools import product
from math import comb


def formula(n):
    t = comb(5*n+4,4)-5*comb(3*n+3,4)+10*comb(n+2,4)
    h,k = 2*n//3,n//2
    u = (2*h+1)*(2*n+1)-3*h*(h+1)
    f = (2*k+1)*(2*n+1)-k*(k+1)
    assert 3*(u+2*(n//3))==4*n*n+6*n+(3 if n%3==0 else -1)
    assert 4*f==7*n*n+(4*n+1 if n%2 else 10*n+4)
    count = t-5*u+5*f-10*(n//3)-1
    assert count%10==0
    return count//10


def enumerate_orbits(n):
    # Determine the final label from the sum. Canonicalize each full orbit.
    reps = set()
    for prefix in product(range(-n,n+1),repeat=4):
        w = prefix+(-sum(prefix),)
        if abs(w[-1])>n or any(w[i]==w[(i+1)%5]==w[(i+2)%5] for i in range(5)):
            continue
        reps.add(min(v[i:]+v[:i] for v in (w,w[::-1]) for i in range(5)))
    return len(reps)


def verify():
    q = [1]
    for factor in [[1,-1]]*5+[[1,1]]*2+[[1,1,1]]:
        p = [0]*(len(q)+len(factor)-1)
        for i,c in enumerate(q):
            for j,d in enumerate(factor):
                p[i+j] += c*d
        q = p
    assert q==[1,-2,-1,3,1,-1,-3,1,2,-1]
    a = [formula(n) for n in range(31)]
    assert a[:10]==[0,5,40,145,400,883,1724,3045,5026,7827]
    assert all(enumerate_orbits(n)==a[n] for n in range(7))
    p = [sum(c*a[n-j] for j,c in enumerate(q) if j<=n) for n in range(len(a))]
    assert p==[0,5,30,60,85,63,28,4,1]+[0]*22
    columns = [sum(p[i::3]) for i in range(3)]
    print("P(1), P(-1), grouped coefficients modulo x^3-1")
    print(sum(p),sum(p[::2])-sum(p[1::2]),columns)
    assert sum(p)!=0 and sum(p[::2])!=sum(p[1::2]) and len(set(columns))>1


if __name__=="__main__":
    verify()
