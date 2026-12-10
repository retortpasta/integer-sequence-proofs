"""Exact finite sums and independent triangle enumeration, Python 3."""
from collections import Counter
from itertools import combinations, product


def weights(k):
    result = Counter()
    for b,d in product(range(-k,k+1), repeat=2):
        h = max(0,b,d)-min(0,b,d)
        if not b*d or h > k:
            continue
        for a in range(1,abs(b*d)+1):
            if b*d % a:
                continue
            c = -(b*d)//a
            w = max(0,a,c)-min(0,a,c)
            result[w] += k+1-h
    return result


def polynomial(k, coeff):
    return (k*(k+1), k*(k+1)+sum(coeff.values()),
            sum(m*(1-w) for w,m in coeff.items()))


def count(n,k,coeff):
    return n*(n+1)*k*(k+1)+sum(m*max(0,n+1-w) for w,m in coeff.items())


def direct(n,k):
    def dist(a,b):
        return (a[0]-b[0])**2+(a[1]-b[1])**2
    total = 0
    for p,q,r in combinations(product(range(n+1),range(k+1)),3):
        a,b,c = sorted([dist(p,q),dist(q,r),dist(p,r)])
        total += (a+b == c)
    return total


def main():
    expected = [(2,4,-2),(6,26,-42),(12,88,-240),(20,228,-930),
                (30,468,-2478),(42,886,-6080),(56,1480,-12216),
                (72,2344,-23112),(90,3516,-40434),(110,5090,-67626),
                (132,7016,-105016),(156,9564,-162094),(182,12572,-236518),
                (210,16230,-337676)]
    for k in range(1,26):
        coeff = weights(k)
        a,b,c = polynomial(k,coeff)
        if k <= 14:
            assert (a,b,c) == expected[k-1]
            print(f"k={k}, quadratic coefficients={(a,b,c)}, starts at {k*k}")
        assert max(coeff) == k*k+1
        for n in range(max(1,k*k-2),k*k+3):
            gap = count(n,k,coeff) - (a*n*n+b*n+c)
            assert (gap == 0) == (n>=k*k)
            if n == k*k-1:
                assert gap == 4
        if k <= 6:
            for n in range(1,10):
                assert direct(n,k) == count(n,k,coeff)
    print("Exact coefficients, thresholds and 54 direct enumerations passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    main()
