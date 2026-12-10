"""Exact finite tests of least witnesses and the prime-switching inequality."""
from bisect import bisect_left
from fractions import Fraction
from itertools import product
from math import gcd, prod


def main():
    limit = 20000
    sigma = [0]*(limit+1)
    for d in range(1, limit+1):
        for m in range(d, limit+1, d):
            sigma[m] += d
    f = [Fraction(0)]+[Fraction(sigma[m],m) for m in range(1,limit+1)]
    levels, indices, witness = [], [], [0]
    for n in range(1,limit+1):
        if not levels or levels[-1] < f[n]:
            levels.append(f[n])
            indices.append(n)
        witness.append(indices[bisect_left(levels, f[n])])
    assert witness[1:21] == [1,2,2,4,2,6,2,6,2,6,2,12,2,4,4,6,2,12,2,12]
    for n in range(1,501):
        assert witness[n] == next(k for k in range(1,n+1) if f[k] >= f[n])

    # At s=8 the maximizing exponent is two for 2, one for 3, and
    # zero for every p >= 5 by monotonicity of the first increment.
    s, M = 8, 12
    def increment(p, a):
        return (1+Fraction(1,sum(p**i for i in range(1,a+1))))**s/p
    assert increment(2,2) > 1 > increment(2,3)
    assert increment(3,1) > 1 > increment(3,2)
    assert increment(5,1) < 1
    peak = f[M]**s/M
    assert all(f[m]**s <= peak*m for m in range(1,limit+1))
    window = (3,5,7)
    weights, occupied = [], set()
    for exps in product((0,1), repeat=len(window)):
        m = 4*prod(p**a for p,a in zip(window,exps))
        weight = f[m]**s/(m*peak)
        weights.append(weight)
        assert weight*m <= witness[m]
        for r in range(1, limit//m+1):
            if gcd(r,prod(window)) == 1:
                n = m*r
                assert n not in occupied and witness[n] >= witness[m]
                occupied.add(n)
    ratios = [increment(p,1) for p in window]
    assert sum(weights) == prod(1+min(z,1/z) for z in ratios)
    print("A073348: first 500 witnesses checked by scan, peak verified through",limit)
    print("Disjoint multiples checked:",len(occupied), "over",len(weights),"choices")


if __name__ == "__main__":
    main()
