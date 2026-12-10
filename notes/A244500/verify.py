"""Independent polynomial enumeration plus the three-letter row algorithm."""
from math import comb
from functools import lru_cache


def roots(length):
    # A row of length m is an X prefix followed by arbitrary Y or Z.
    # Store masks of Y and Z. Position zero is the least significant bit.
    shorter = [(0,0,1)]
    yield 1
    for m in range(1,length+1):
        longer = []
        for prefix in range(m+1):
            for suffix in range(1<<(m-prefix)):
                y = suffix << prefix
                z = ((1<<m)-(1<<prefix)) ^ y
                ways = sum(v for u,w,v in shorter
                           if not ((y & ((1<<(m-1))-1)) & ~u or w & ~(z>>1)))
                longer.append((y,z,ways))
        yield sum(v for _,_,v in longer)
        shorter = longer


def independence(n):
    # Compute the independence polynomial directly from the distance test.
    # No residue split, optimum formula, or colour model is used.
    points = [(a,b) for a in range(n) for b in range(n-a)]
    N = len(points)
    adj = []
    for a,b in points:
        adj.append(sum(1<<j for j,(c,d) in enumerate(points)
                       if (a-c)**2+(a-c)*(b-d)+(b-d)**2==3))

    @lru_cache(None)
    def poly(mask):
        if not mask:
            return (1,)
        # Split disconnected components using flood fill.
        piece = todo = mask & -mask
        while todo:
            bit = todo & -todo
            todo ^= bit
            fresh = adj[bit.bit_length()-1] & mask & ~piece
            piece |= fresh
            todo |= fresh
        if piece!=mask:
            f,g = poly(piece),poly(mask^piece)
            result = [0]*(len(f)+len(g)-1)
            for i,x in enumerate(f):
                for j,y in enumerate(g):
                    result[i+j] += x*y
            return tuple(result)
        bit = mask & -mask
        v = bit.bit_length()-1
        f,g = poly(mask^bit),poly(mask & ~(bit|adj[v]))
        result = list(f)+[0]*max(0,len(g)+1-len(f))
        for j,y in enumerate(g):
            result[j+1] += y
        return tuple(result)
    return poly((1<<N)-1)


def verify():
    b = list(roots(10))
    print("one-class counts",b)
    assert [x*x for x in b[:10]]==[1,9,196,6084,219024,8450649,338265664,
                                  13840346025,574510941225,24093764931600]
    for j in range(1,6):
        c = comb(2*j+2,j+1)//(j+2)
        for n,alpha,count in ((3*j-2,j*(3*j-1)//2,b[j-1]**2),
                              (3*j-1,3*j*(j+1)//2,1),
                              (3*j,3*j*(j+1)//2,c**3)):
            f = independence(n)
            assert len(f)==alpha+1 and f[-1]==count
            if n==3*j-1:
                assert f[-2]==3*j*j
    print("checked independence polynomials for sides 1 through 15")
    print("side 31 maximum configurations",b[10]**2)


if __name__=="__main__":
    verify()
