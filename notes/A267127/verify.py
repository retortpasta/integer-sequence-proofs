"""Rule 99. Integer evaluations proving two polynomial identities."""
FACTORS = [(2,0), (2,4), (2,1), (2,3), (3,3)]

def value(n,i):
    if abs(i) > (n+1)//2:
        return n%2
    if i < 0:
        return int((i-n)%3 != 2)
    return int((i+n)%3 == 0)

def step(left,center,right):
    return (99 >> (4*left + 2*center + right)) & 1

def coefficient(n,b):
    result = 0
    for i in range(-n,n+1):
        result = b*result + value(n,i)
    return result

def numerator(b):
    return [1,b**2,-1-b**4,1-b**3-b**2,0,-b**4,
            -b**9+b**8+b**4-b**3,b**7,b**10+b**9-b**8+b**7+b**6,0,-2*b**10]

def root_product(b):
    # Product of y^10 N(1/y) at the roots of each y^d - b^a.
    total = 1
    for d,a in FACTORS:
        s = b**a
        r = [0]*d
        for j,c in enumerate(reversed(numerator(b))):
            r[j%d] += c * s**(j//d)
        e,f = r[:2]
        if d == 2:
            total *= e*e - s*f*f
        else:
            g = r[2]
            total *= e**3+s*f**3+s**2*g**3-3*s*e*f*g
    return total

def main():
    # Induction base and transition types.
    assert value(0,0) == 1
    for n in range(16):
        for i in range(-n-1,n+2):
            assert step(*(value(n,j) for j in (i-1,i,i+1))) == value(n+1,i)
    # Direct evolution for additional consistency checks.
    row = [1]
    for n in range(101):
        assert row == [value(n,i) for i in range(-n,n+1)]
        padded = [n%2]*2 + row + [n%2]*2
        row = [step(*padded[j:j+3]) for j in range(len(row)+2)]
    assert [coefficient(n,10) for n in range(6)] == [1,100,1010,1101001,1100100,11101010011]
    assert [coefficient(n,2) for n in range(6)] == [1,4,10,105,100,1875]
    # Degree at most 69 in b.
    for b in range(70):
        h = [coefficient(n,b) for n in range(30)]
        for d,a in FACTORS:
            for n in range(29,d-1,-1):
                h[n] -= b**a*h[n-d]
        assert h == numerator(b)+[0]*19
    # Loose degree bound 5*(3*30+8) = 490.
    for b in range(491):
        target = (b**72*(b-1)**25*(b+1)**12*(b*b+1)**4
                  *(b*b-b+1)**4*(b*b+b+1)**12)
        assert root_product(b) == target
    print("All Rule 99 polynomial identities verified. Order 11 for every integer base >= 2.")

if __name__ == "__main__":
    main()
