"""Exact arithmetic for the two-term asymptotic of OEIS A399659. Python 3.9+."""
from fractions import Fraction as Q
from math import gcd, comb, lcm

R = Q(71,100)
assert (1-R**2)**2 - R**11*(1+R**2) - 5*R**26 > Q(1,5)
assert (1+R**2)**2 + R**11*(1+R**2) + 5*R**26 < 3
assert 25*R**26 < 1 and 5*R**22 < Q(1,300)
assert R / (1+R**2) > Q(47,100)


def determinants():
    # Coefficients in increasing order. A common denominator 100**34 is
    # introduced only after P_3 and P_4 have been built.
    a,b = [1],[1,-1,-1]
    for i in range(1,5):
        c = [0]*(len(b)+2*i+3)
        for j,x in enumerate(b):
            c[j] += x
            c[j+2] -= 2*x
            c[j+4] += x
            c[j+2*i+1] -= x
            c[j+2*i+3] -= x
        for j,x in enumerate(a):
            c[j+4*i+2] -= x
        a,b = b,c
    assert len(b)==35
    return [[x*71**i*100**(34-i) for i,x in enumerate(p)] for p in (a,b)]


def circle_test(a,b):
    # Form 300**2 |b|**2 - |a|**2 using cos(theta) = 2u-1.
    n = len(b)-1
    h = [0]*(n+1)
    t0,t1 = [1],[-1,2]
    for k in range(n+1):
        c = sum(p[j]*p[j+k]*w for p,w in ((b,90000),(a,-1))
                for j in range(len(p)-k))
        for j,x in enumerate(t0):
            h[j] += (2 if k else 1)*c*x
        # T_{k+2} = (4u-2) T_{k+1} - T_k
        t2 = [0]*(len(t1)+1)
        for j,x in enumerate(t1):
            t2[j] -= 2*x
            t2[j+1] += 4*x
        for j,x in enumerate(t0):
            t2[j] -= x
        t0,t1 = t1,t2
    # Bernstein form on [0,1], clearing a common positive denominator.
    d = lcm(*(comb(n,j) for j in range(n+1)))
    z = [sum(h[j]*comb(i,j)*(d//comb(n,j)) for j in range(i+1))
         for i in range(n+1)]

    def certify(v,depth):
        if min(v)>0:
            return 1
        assert depth<40
        left,right = [],[]
        while v:
            left.append(v[0] << (len(v)-1))
            right.append(v[-1] << (len(v)-1))
            v = [x+y for x,y in zip(v,v[1:])]
        return certify(left,depth+1)+certify(right[::-1],depth+1)
    return certify(z,0)


def disk_count(b):
    roots = 0
    while len(b)>1:
        f,l = b[0],b[-1]
        assert abs(f)!=abs(l)
        if abs(l)>abs(f):
            roots += 1
            b = [x*l-z*f for x,z in zip(b,b[::-1])][1:]
        else:
            b = [x*f-z*l for x,z in zip(b,b[::-1])][:-1]
        g = gcd(*b)
        assert g
        b = [x//g for x in b]
    assert b[0]
    return roots


D = 10**55


class I:
    """Closed interval [lo/D,hi/D], rounded out with integer arithmetic."""
    def __init__(self,lo,hi):
        assert lo<=hi
        self.lo,self.hi = lo,hi

    def __neg__(self):
        return I(-self.hi,-self.lo)

    def __add__(self,other):
        return I(self.lo+other.lo,self.hi+other.hi)

    def __sub__(self,other):
        return self+(-other)

    def __mul__(self,other):
        p = [x*y for x in (self.lo,self.hi) for y in (other.lo,other.hi)]
        return I(min(p)//D,-((-max(p))//D))

    def __truediv__(self,other):
        assert not (other.lo<=0<=other.hi)
        return self*I(D**2//other.hi,-((-D**2)//other.lo))

    def __pow__(self,n):
        assert n>=0
        t = scalar(1)
        for _ in range(n):
            t = t*self
        return t

    def check(self,digits):
        x = Q(digits)
        step = Q(1,10**len(digits.split('.')[1]))
        assert x < Q(self.lo,D) <= Q(self.hi,D) < x+step
        print(f"    {digits} < value < {digits} + {step}")


def scalar(n):
    return I(n*D,n*D)


def evaluate(s):
    one,two = scalar(1),scalar(2)
    q = s**2
    v,w = I(D//5,3*D),I(-300*D,300*D)
    for j in range(23,-1,-1):
        if j:
            k = 2*j+1
            b = (one-q)**2-s**k*(one+q)
            db = -scalar(4)*s*(one-q)-scalar(k)*s**(k-1)*(one+q)-two*s**(k+1)
        else:
            b,db = one-q-s,-two*s-one
        m = 4*j+6
        v,w = b-s**m/v, db-scalar(m)*s**(m-1)/v+s**m*w/(v**2)
    return v,w


def isolate(seed,rate,amplitude):
    x = int(seed)*10**(55-len(seed))
    y = x+10**(55-len(seed))
    assert 0 < x < y < 70*D//100
    left = evaluate(I(x,x))[0]
    right = evaluate(I(y,y))[0]
    assert (left*right).hi<0
    s = I(x,y)
    derivative = evaluate(s)[1]
    one = scalar(1)
    print(f"s in 0.{seed}...; rate and amplitude")
    ((one+s**2)/s).check(rate)
    (-(one-s**2)**2/(s*derivative)).check(amplitude)


if __name__=='__main__':
    a,b = determinants()
    leaves = circle_test(a,b)
    count = disk_count(b)
    assert count==2
    print(f"Bernstein test passed ({leaves} intervals), disk count = {count}")
    isolate("55885061805860623021553361","2.348237562773644152","0.162428159393913312")
    isolate("68215407558792298156180889","2.148098553216584148","0.029910861582238064")
