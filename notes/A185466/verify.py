from itertools import product
from collections import defaultdict

COEFFICIENTS = [
    104,2676,66061,708971,6088957,8852784,-371157407,-543087128,
    5545174894,1835298029,-3261823666,-25555678550,-8069636216,
    16994638590,67227847727,39197027596,103608988563,-171047790416,
    -143516196947,-43649533509,14012344260,371098659594,7113336301,
    189315229650,-117831739147,-56266340098,-18756750596,14393750872,
    -3180928848,414512536,38283144,-14771456,-35984,-34336,-2080,1344]


def graph(k):
    states = []
    begin = defaultdict(list)
    for u,v in product(product((0,1),repeat=k),repeat=2):
        delta = tuple(a*d-b*c for a,b,c,d in zip(u,u[1:],v,v[1:]))
        if all(x != y for x,y in zip(delta, delta[1:])):
            begin[u].append(len(states))
            states.append((v,delta))
    return [[j for j in begin[v] if all(x!=y for x,y in zip(d,states[j][1]))]
            for v,d in states]


def gcd_degree(a,b,p):
    while b:
        r=[x%p for x in a]
        while len(r)>=len(b):
            c=r[-1]*pow(b[-1],-1,p)
            h=len(r)-len(b)
            for j,x in enumerate(b):
                r[h+j]=(r[h+j]-c*x)%p
            while r and not r[-1]:
                r.pop()
        a,b=b,r
    return len(a)-1


if __name__ == '__main__':
    g = graph(9)
    assert (len(g),sum(map(len,g))) == (7934,29506)
    history = [[1]*len(g)]
    for _ in range(78):
        v = history[-1]
        history.append([sum(v[j] for j in row) for row in g])
    assert [sum(v) for v in history[:6]] == [7934,29506,258056,3709535,37562322,505270226]
    q = [1] + [x for c in COEFFICIENTS for x in (0,-c)]
    assert len(q) == 73
    assert all(sum(c*history[78-j][i] for j,c in enumerate(q)) == 0
               for i in range(len(g)))
    a = [0]+[sum(v) for v in history]
    p = [sum(c*a[i-j] for j,c in enumerate(q) if j<=i) for i in range(79)]
    assert p[-1] == 1939875840
    assert p[-1]%1000003 and q[-1]%1000003
    assert gcd_degree(p,q,1000003)==0
    print('A185466 OK: 7934 zero coordinates, numerator degree 78, reduced order 72')
    for j in (0,1):
        r = p[j::2]
        assert r[-1] % 1000003
        assert gcd_degree(r, q[::2], 1000003) == 0
    print('Both parity subsequences have reduced order 36')
