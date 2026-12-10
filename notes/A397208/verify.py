"""Check A397208 by two counts and enumerate small local prime factors."""
from fractions import Fraction
from itertools import product
from math import isqrt


def primes_up_to(n):
    ok = [False, False] + [True]*(n-1)
    for p in range(2, isqrt(n)+1):
        if ok[p]:
            for k in range(p*p, n+1, p):
                ok[k] = False
    return ok, [p for p in range(n+1) if ok[p]]


def main():
    ok, primes = primes_up_to(10000)
    counts = []
    for i, p in enumerate(primes):
        direct = sum((p+q) % 4 == 0 and ok[(p+q)//4] for q in primes[:i])
        other = sum(ok[r] and ok[4*r-p] for r in range(p//4+1, (p+1)//2))
        assert direct == other
        counts.append(direct)
    assert counts[:25] == [0,0,1,1,0,1,2,0,1,1,1,2,2,0,2,1,1,2,0,2,3,2,1,3,2]
    assert [p for p, v in zip(primes, counts) if not v] == [2,3,11,19,43,67]
    for ell in primes[:6]:
        for k in (1, 2, 3):
            good = sum(x != 0 and all(r and (4*r-x) % ell for r in rs)
                       for x, *rs in product(range(ell), repeat=k+1))
            normalized = Fraction(good, ell**(k+1)) * Fraction(ell, ell-1)**(2*k+1)
            predicted = 2 if ell == 2 else 1-Fraction(1, (ell-1)**2)
            assert normalized == predicted**k
    half_product = Fraction(1, 2)
    for p in primes[1:]:
        half_product *= 1-Fraction(1, (p-1)**2)
    # The omitted sum is bounded by sum_{m>=10000} 1/m^2.
    lower_bound = half_product * (1-Fraction(1,9999))
    assert Fraction(3300,10000) < lower_bound < half_product < Fraction(3301,10000)
    print("A397208: checked", len(primes), "prime inputs and 18 local factors.")
    print("Bounds on the limiting coefficient:", float(lower_bound), float(half_product))


if __name__ == "__main__":
    main()
