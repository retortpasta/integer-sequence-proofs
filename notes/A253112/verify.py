"""OEIS A253112. Exact transfer for a three-column knight graph."""
from collections import Counter, deque
from functools import lru_cache
from itertools import product
from math import comb

def distance(i):
    if i < 3:
        return [(0, 3, 2), (3, 4, 1), (2, 1, 4)][i]
    q, r = divmod(i - 3, 4)
    return tuple(2*q + s for s in [(3,2,3), (2,3,2), (3,4,3), (4,3,4)][r])

def bfs(h):
    d = [[None]*3 for _ in range(h)]
    d[0][0] = 0
    queue = deque([(0,0)])
    while queue:
        i, j = queue.popleft()
        for k in range(max(i-2,0), min(i+3,h)):
            for l in range(3):
                if abs(k-i)+abs(l-j) == 3 and d[k][l] is None:
                    d[k][l] = d[i][j] + 1
                    queue.append((k,l))
    return list(map(tuple,d))

def rows(d):
    return product(*(range(min(x,2)+1) if x is not None else (0,) for x in d))

def compatible(d0,d1,x,y,gap):
    for i,j in product(range(3),repeat=2):
        if abs(i-j)+gap == 3:
            assert abs(d0[i]-d1[j]) == 1
            if (d1[j]-d0[i])*(y[j]-x[i]) not in (0,1):
                return False
    return True

@lru_cache(None)
def choices(d0,d1,d2,x,y):
    return [z for z in rows(d2) if compatible(d1,d2,y,z,1) and compatible(d0,d2,x,z,2)]

def transfer(distances):
    d = distances
    a = Counter({(x,y):1 for x in rows(d[0]) for y in rows(d[1]) if compatible(d[0],d[1],x,y,1)})
    for j in range(2,len(d)):
        b = Counter()
        for (x,y),value in a.items():
            for z in choices(d[j-2],d[j-1],d[j],x,y):
                b[y,z] += value
        a = b
        yield a

NEWTON = {
    11: [2327441, 16554282, 55404296, 102418576, 113729760, 78705664, 33728512, 8323072, 917504],
    12: [3609337, 21682146, 65335816, 112867984, 119959520, 80733184, 34015232, 8323072, 917504],
    13: [6243433, 31470574, 84658768, 135461768, 136374880, 88137216, 35952640, 8552448, 917504],
    14: [8189113, 36588106, 92033960, 141700872, 139521632, 89034240, 36067328, 8552448, 917504],
}

def main():
    # The first five rows and the four possible extensions certify all distances.
    assert bfs(5) == [distance(i) for i in range(5)]
    for i in range(5,9):
        for j in range(3):
            diffs = [distance(i)[j]-distance(i-g)[k] for g in (1,2)
                     for k in range(3) if abs(k-j)+g == 3]
            assert 1 in diffs and set(diffs) <= {-1,1}
    assert bfs(51) == [distance(i) for i in range(51)]
    vec = [None] + list(transfer(bfs(51)))
    for n in (1,2):
        vec[n] = list(transfer(bfs(n+2)))[-1]
    a = [0] + [sum(r.values()) for r in vec[1:]]
    assert a[1:11] == [53,272,1342,4619,14541,34786,113891,233392,525617,853971]
    for n in (47,48,49):
        blocks = [vec[n-4*j] for j in range(10)]
        residual = [sum((-1)**j*comb(9,j)*b[s] for j,b in enumerate(blocks))
                    for s in set().union(*blocks)]
        print(n, "residual support", sum(v != 0 for v in residual))
        assert sum(residual) == 0
        if n == 49:
            assert not any(residual)
    for start, coeff in NEWTON.items():
        for k in range(9):
            assert a[start+4*k] == sum(comb(k,j)*c for j,c in enumerate(coeff))
    numerator = [sum((-1)**j*comb(8,j)*(a[i-4*j] - (a[i-4*j-1] if i>4*j else 0))
                     for j in range(min(8,i//4)+1)) for i in range(50)]
    assert not any(numerator[44:]) and numerator[43] != 0
    assert sum(numerator) == 917504
    assert sum((-1)**i*c for i,c in enumerate(numerator)) == -917504
    assert [sum((-1)**(i//2)*numerator[i] for i in range(p,50,2)) for p in range(2)] == [0,-458752]
    print("Last nonzero numerator coefficient", numerator[43])
    print("A253112 passed. Least order 33, least quasiperiod 4.")

if __name__ == "__main__":
    main()
