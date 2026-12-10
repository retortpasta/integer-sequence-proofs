from itertools import product
from math import comb


def edge(x, y):
    return all(a+b <= c+d and a+c <= b+d for a,b,c,d in zip(x,x[1:],y,y[1:]))


def check(h):
    words = list(product(range(2), repeat=h))
    graph = [[j for j, y in enumerate(words) if edge(x,y)] for x in words]
    if h >= 4:
        H = h-2
        sorted_rows = [(0,)*(h-i)+(1,)*i for i in range(h+1)]
        W = {(a,c): (0,)*a + (1,0)*((h-a-c)//2) + (1,)*c
             for a in range(H+1) for c in range(H-a+1) if (H-a-c)%2 == 0}
        types = sorted_rows + list(W.values())
        allowed = {(x,y) for x in sorted_rows for y in sorted_rows if y >= x}
        allowed.update([(sorted_rows[1], W[H,0]), (W[0,H],sorted_rows[-2])])
        allowed.update((x,y) for (a,c), x in W.items() for (d,e),y in W.items()
                       if d==abs(a-1) and c==abs(e-1))
        assert {(x,y) for x in types for y in types if edge(x,y)} == allowed
        assert [x for x in words if edge(x,W[H,0])] == [sorted_rows[1]]
        assert [x for x in words if edge(x,sorted_rows[1])] == sorted_rows[:2]
    if h == 2:
        q = [1,-2,0,1]
        last = 3
    else:
        r = max(h+1,5)
        q = [(-1)**i*(comb(r,i)-(comb(r,i-1) if i else 0)) for i in range(r+2)]
        last = 6 if h == 3 else 2*h-1
    # All terms used in the first tested residual have k >= 1.
    # The residual is a fixed linear combination of powers of a 2^h-state matrix.
    v = [1]*len(words)
    a = [0]
    for _ in range(last+len(words)):
        v = [sum(v[j] for j in row) for row in graph]
        a.append(sum(v))
    residuals = [sum(c*a[i-j] for j,c in enumerate(q) if j <= i) for i in range(len(a))]
    assert not any(residuals[last+1:])
    if h == 2:
        assert residuals[1:4] == [8,0,-4]
    if h == 3:
        assert residuals[1:7] == [16,-32,8,26,-23,6]
    print('A204651 OK height', h, 'first terms', a[1:5])


if __name__ == '__main__':
    for h in range(2,9):
        check(h)
