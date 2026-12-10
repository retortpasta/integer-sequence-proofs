"""An exact common-denominator certificate using nonnegative rays."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import gcd


@cache
def det(a):
    if not a:
        return 1
    return sum((-1)**j * e * det(tuple(row[:j]+row[j+1:] for row in a[1:]))
               for j,e in enumerate(a[0]) if e)


def inequalities(s):
    return [tuple(w[i]-w[i+1] for w in s) for i in range(len(s[0])-1)]


def nonnegative(rows, v):
    return all(sum(r*t for r,t in zip(row,v)) >= 0 for row in rows)


def rays(s):
    m = len(s)
    rows = inequalities(s) + [tuple(int(i==j) for j in range(m)) for i in range(m)]
    result = set()
    for a in combinations(rows, m-1):
        v = tuple((-1)**j*det(tuple(row[:j]+row[j+1:] for row in a)) for j in range(m))
        g = gcd(*v)
        if not g:
            continue
        v = tuple(x//g if sum(v)>0 else -x//g for x in v)
        if nonnegative(rows,v):
            result.add(v)
    return result


def supports(k):
    words = list(product((0,1), repeat=k))
    for m in range(1,len(words)+1):
        for s in combinations(words,m):
            if any(sum(x)<sum(y) for x,y in zip(s,s[1:])):
                continue
            cols = list(zip(*s))
            if cols != sorted(cols):
                continue
            r = rays(s)
            if all(any(v[i] for v in r) for i in range(m)):
                yield s,r


def multiply(a,b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out


def coprime(a,b,p=101):
    assert a[-1]%p and b[-1]%p
    while b:
        r = [x%p for x in a]
        while len(r)>=len(b):
            c = r[-1] * pow(b[-1],-1,p)
            h = len(r)-len(b)
            for i,v in enumerate(b):
                r[i+h] = (r[i+h]-c*v)%p
            while r and not r[-1]:
                r.pop()
        a,b = b,r
    return len(a)==1


def certify(k,target_m,target_num,target_den):
    data = list(supports(k))
    assert len(data) == (2,3,5,14)[k-1]
    powers = Counter()
    for s,r in data:
        powers |= Counter(map(sum,r))
    assert max(powers) <= 5
    assert tuple(powers[i] for i in range(1,6)) == target_m
    den = [1]
    for d,m in powers.items():
        for _ in range(m):
            den = multiply(den,[1]+[0]*(d-1)+[-1])
    a = [0]*len(den)
    for s,r in data:
        rows = inequalities(s)
        for cuts in combinations(range(1,len(den)),len(s)):
            v = tuple(y-x for x,y in zip((0,)+cuts,cuts))
            if nonnegative(rows,v):
                a[cuts[-1]] += 1
    num = multiply(a,den)[:len(den)]
    q = [1]
    for factor in target_den:
        q = multiply(q, factor)
    assert multiply(num,q) == multiply(target_num,den)
    assert coprime(target_num,q)
    print('A266547 OK', k, 'order',len(q)-1, 'checks through',len(a)-1)


if __name__ == '__main__':
    x1, x2, x3, x4, x5 = [1,-1],[1,1],[1,1,1],[1,0,1],[1,1,1,1,1]
    certify(1,(1,0,0,0,0),[0,2],[x1])
    certify(2,(1,1,0,0,0),[0,2,1,-2],[x1,x1,x2])
    certify(3,(1,1,1,0,0),[0,2,-1,1,-3,2],[x1]*3+[x3])
    certify(4,(1,4,2,1,1),[0,2,2,-2,0,-2,-1,1,5,4,3,-1,-2,-2,-1,4,2,-2],
            [x1]*6+[x2]*3+[x3,x4,x5])
