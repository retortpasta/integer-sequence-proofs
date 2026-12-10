"""Parity-polynomial certificate for eight-square bishop tours (Python 3)."""
from collections import Counter
from itertools import permutations, product, combinations
from math import comb
from fractions import Fraction as F


def incidence_classes(length):
    """Canonical ordered walks, grouped by the incidence graph of used squares."""
    ans = Counter()
    path = {(0,0)}

    def visit(a,b,r,s):
        if len(path) == length:
            pairs = path if r<=s else {(j,i) for i,j in path}
            small,big = sorted((r,s))
            cols = [tuple(i for i,j in pairs if j == t) for t in range(big)]
            key = min(tuple(sorted(tuple(sorted(perm[i] for i in col)) for col in cols))
                      for perm in permutations(range(small)))
            ans[small,key] += 1
            return
        for i in range(r+1):
            if (i,b) not in path:
                path.add((i,b))
                visit(i,b,max(r,1+i),s)
                path.remove((i,b))
        for j in range(s+1):
            if (a,j) not in path:
                path.add((a,j))
                visit(a,j,r,max(s,1+j))
                path.remove((a,j))

    visit(0,0,1,1)
    return ans


def rank_profiles(classes):
    """Order the first side by decreasing absolute value, tie-break by sign."""
    ans = Counter()
    for (r,cols),mult in classes.items():
        for ranks in permutations(range(r)):
            order = tuple(sorted(min(ranks[i] for i in col) for col in cols))
            ans[r,order] += mult
    return ans


def eval_classes(n,profiles):
    L = n-1
    total = 0
    for (r,order),mult in profiles.items():
        for parity in range(2):
            pool = sorted((i for i in range(-L,L+1) if i%2 == parity),
                          key=lambda i: (-abs(i), i))
            for u in combinations(pool,r):
                ways = mult
                for j,i in enumerate(order):
                    cap = L+1-abs(u[i])
                    if cap<=j:
                        ways = 0
                        break
                    ways *= cap-j
                total += ways
    return total


def brute(n,length):
    squares = list(product(range(n),repeat=2))
    moves = {a:[b for b in squares if a != b
                and abs(a[0]-b[0]) == abs(a[1]-b[1])] for a in squares}

    def walk(last,seen):
        if len(seen) == length:
            return 1
        return sum(walk(b,seen | {b}) for b in moves[last] if b not in seen)
    return sum(walk(a,{a}) for a in squares)


def target(n):
    p = [F(-31395,16), F(31519,2), F(-50452903,1260), F(13521503,270),
         F(-4517641,120), F(224087,12), F(-93658,15), F(60857,45),
         F(-428119,2520), F(503,54)]
    q = [F(31395,16), F(-55203,10), F(20473,4), F(-4275,2), F(3349,8), F(-629,20)]
    return (sum(v*n**i for i,v in enumerate(p))
            + (-1)**n*sum(v*n**i for i,v in enumerate(q)))


def main():
    classes = incidence_classes(8)
    print("patterns and classes:",sum(classes.values()),len(classes))
    numerator = [0]*4 + [8*c for c in
              [48,10841,164036,980511,2981932,5786766,6924788,5849090,
               3007252,1111577,201048,23391]]
    assert sum(numerator) and sum(n*(-1)**j for j,n in enumerate(numerator))
    denominator = [0]*17
    for i,j in product(range(11),range(7)):
        denominator[i+j] += (-1)**i*comb(10,i)*comb(6,j)
    print("denominator after multiplying by 1-x:",
          [v-u for u,v in zip([0]+denominator,denominator+[0])])
    profiles = rank_profiles(classes)
    terms = [0]
    for n in range(1,22):
        val = eval_classes(n,profiles)
        terms.append(val)
        assert target(n) == val
        assert sum(denominator[d]*terms[n-d] for d in range(min(16,n)+1)) == (
                    numerator[n] if n<len(numerator) else 0)
        if n<=5:
            assert brute(n,8)==val
        print(n,val)
    for parity in (0,1):
        diffs = terms[2+parity::2]
        for _ in range(9):
            diffs = [b-a for a,b in zip(diffs,diffs[1:])]
        assert len(diffs) == 1 and diffs[0] > 0
    print("Both degree bounds checked against ten points each.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    main()
