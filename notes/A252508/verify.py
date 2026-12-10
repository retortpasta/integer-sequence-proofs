"""Exact transition quotient for the two overlapping windows of A252508."""
from collections import Counter
from itertools import product

S = {0,2,5,6,7}
Q = [1,-2,-2,-28,46,50,302,-339,-444,-1659,708,1726,5313,1724,-2968,
     -10952,-9601,1890,15584,17207,452,-16151,-18538,-1742,12916,15168,
     2082,-8130,-9975,-1924,3684,4042,880,-880,-440]


def allowed(a,b,c):
    return (all(x+y+z in S for x,y,z in zip(a,b,c)) and
            all(a[j]+b[j+1]+c[j+2] not in S and
                c[j]+b[j+1]+a[j+2] not in S for j in range(2)))


def quotient():
    rows = [r for r in product(range(4),repeat=4)
            if sum(r[:3]) in S and sum(r[1:]) in S]
    edges = {(a,b):[(b,c) for c in rows if allowed(a,b,c)] for a in rows for b in rows}
    print("rows, pairs, triples",len(rows),len(edges),sum(map(len,edges.values())))
    classes = dict.fromkeys(edges,0)
    while True:
        ids,new = {},{}
        for s,out in edges.items():
            key = (classes[s],tuple(sorted(classes[t] for t in out)))
            new[s] = ids.setdefault(key,len(ids))
        if classes==new:
            break
        classes = new
    graph = {}
    for s,out in edges.items():
        counts = Counter(classes[t] for t in out)
        assert graph.setdefault(classes[s],counts)==counts
    return Counter(classes.values()),graph


def test_gcd(P,p):
    def clean(f):
        a = [v%p for v in f]
        while a and a[-1]==0:
            a.pop()
        return a
    a,b = clean(P),clean(Q)
    if len(b)!=len(Q):
        return False
    while b:
        while len(a)>=len(b):
            c = a[-1]*pow(b[-1],-1,p)
            for i,v in enumerate(reversed(b)):
                a[-i-1] -= c*v
            a = clean(a)
        a,b = b,clean(a)
    return len(a)==1


def verify():
    factorization = [1]
    for factor in ([1,0,-1], [1,1,1], [1,0,0,-2], [1,0,0,-4],
                   [1,-1,2,-1], [1,-2,-3,-1], [1,0,0,-7,0,0,-1,0,0,-5],
                   [1,0,0,-12,0,0,18,0,0,-11]):
        z = [0]*(len(factorization)+len(factor)-1)
        for i,x in enumerate(factorization):
            for j,y in enumerate(factor):
                z[i+j] += x*y
        factorization = z
        assert sum(abs(c)*3**(len(factor)-1-i) for i,c in enumerate(factor) if i) < 3**(len(factor)-1) or factor==[1,-2,-3,-1]
    assert factorization==Q
    v,g = quotient()
    size = len(g)
    print("stable classes", size)
    a = [0]
    for n in range(1,42+size):
        w = Counter()
        for s,c in v.items():
            for t,multiplicity in g[s].items():
                w[t] += c*multiplicity
        v = w
        a.append(sum(w.values()))
    assert a[1:9]==[1515,1644,3980,9277,25197,76113,231372,698936]
    r = [sum(c*a[n-i] for i,c in enumerate(Q) if i<=n) for n in range(len(a))]
    print("numerator",r[:42])
    assert r[41]!=0 and r[42:]==[0]*size
    print("gcd one modulo", next(p for p in (3,5,7,11,13,17,19,23,29,31,37)
                                  if test_gcd(r[:42],p)))


if __name__=="__main__":
    verify()
