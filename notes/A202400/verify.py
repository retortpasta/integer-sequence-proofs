"""Distance-two arrays. Exact row transfers and two modular certificates."""
from collections import defaultdict
from itertools import product

# Constant terms first. Generating function x*N(x)/D(x).
# U*N = 1 mod (17, D).
DATA = {
    3: (
        [126, 189, 1029, 1828, 1733, 2727, -580, -3169, -1651, -1692,
         -643, 25, -66, 36],
        [1, -2, 1, -18, -44, -38, -80, 0, 80, 38, 44, 18, -1, 2, -1],
        [-5, -8, -6, 4, 8, 3, -4, -2, -6, -7, 1, 2],
    ),
    4: (
        [441, -245, 2401, -269, -2381, 433, -477, 81],
        [1, -6, 6, -30, 0, 30, -6, 6, -1],
        [1, 1, 3, -4, 8, -5, 6, 8],
    ),
}


def multiply(*polys):
    out = [1]
    for p in polys:
        new = [0] * (len(out)+len(p)-1)
        for i, x in enumerate(out):
            for j, y in enumerate(p):
                new[i+j] += x*y
        out = new
    return out


def check_inverse(n, d, u):
    a = multiply(u, n)
    while len(a) >= len(d):
        v = a[-1]*pow(d[-1], -1, 17)
        for j, c in enumerate(reversed(d)):
            a[-1-j] -= v*c
        assert a.pop() % 17 == 0
    assert [x % 17 for x in a] == [1]+[0]*(len(a)-1)


def row_counts(w, bound):
    """One transition for every valid next row. Bits encode zeros."""
    rows = [x for x in range(1 << w) if not x & (x >> 2)]
    states = {(0, 0): 1}
    totals = [1]
    for h in range(1, bound+1):
        nxt = defaultdict(int)
        for (a, b), count in states.items():
            for c in rows:
                if not a & c:
                    nxt[b, c] += count
        states = nxt
        totals.append(sum(states.values()))
    return totals, len(rows)**2


def formula(w, bound):
    p, q = [1, 2], [1, 3]
    for _ in range(bound):
        p.append(p[-1]+p[-2])
        q.append(2*q[-1]+q[-2])
    b = [x*y for x, y in zip(p if w == 3 else q, q)]
    return [b[h//2]*b[(h+1)//2] for h in range(bound+1)]


def brute(h, w):
    def good(word):
        return '000' not in word and '010' not in word

    valid = [''.join(row) for row in product("01", repeat=w)
             if good(''.join(row))]
    return sum(all(good(''.join(col)) for col in zip(*rows))
               for rows in product(valid, repeat=h))


def main():
    for w, (n, d, u) in DATA.items():
        factors = [[1, 0, -1], [1, 0, 6, 0, 1]]
        factors += ([[1, 0, 3, 0, 1], [1, -2, -7, -2, 1]]
                    if w == 3 else [[1, -6, 1]])
        assert d == multiply(*factors)
        check_inverse(n, d, u)
        raw, dimension = row_counts(w, 110)
        assert raw == formula(w, 110)
        assert raw[:5] == [brute(h, w) for h in range(5)]
        coefficients = multiply(raw[3:], d)[:len(raw)-3]
        zeros = coefficients[len(n):]
        assert len(zeros) >= dimension and not any(zeros)
        assert coefficients[:len(n)] == n
        print(f"width {w}, transfer dimension {dimension}, order {len(d)-1}, "
              f"{len(zeros)} checked zero residuals")
    print("All checks passed.")


if __name__ == "__main__":
    main()
