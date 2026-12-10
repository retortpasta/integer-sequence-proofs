"""Two finite reachability certificates and an independent exact-cover test."""
from functools import lru_cache
from itertools import product

PATTERNS = [((0,0),(0,1),(0,2)), ((0,0),(1,0),(1,1),(2,1))]


def orientations():
    for pattern in PATTERNS:
        fixed = set()
        for flip, sx, sy in product(range(2), (-1,1), (-1,1)):
            pts = [(sx*p[flip],sy*p[1-flip]) for p in pattern]
            a = min(x for x,y in pts)
            b = min(y for x,y in pts)
            fixed.add(tuple(sorted((x-a,y-b) for x,y in pts)))
        yield from sorted(fixed)


def placements():
    for shape in orientations():
        for r in range(4-max(y for x,y in shape)):
            yield sum(1 << (4*x+y+r) for x,y in shape), int(len(shape)==4)


MOVES = tuple(placements())


def extend(states, cap):
    """Close under shifts and tromino moves, collecting the next Z frontier."""
    found = set(states)
    todo = list(found)
    nexts = set()
    for mask,t in todo:
        if mask & 15 == 15:
            steps = [(mask >> 4,t,False)]
        else:
            bit = ~mask & (mask+1)
            steps = [(mask | piece, t+1-z if cap is not None else 0, z)
                     for piece,z in MOVES if not (mask & piece) and bit & piece]
        for a,b,c in steps:
            if cap is not None and b > cap:
                continue
            key = a,b
            if c:
                nexts.add(key)
            elif key not in found:
                found.add(key)
                todo.append(key)
    return found, nexts


def frontier_check():
    old = []
    states = {(0,0)}
    expected = [{0,4,8,12}, set(), set(), {8,12}, {12}, {8,12},
                {8,12}, {12}, {8,12}, {12}, {8,12}]
    for z in range(11):
        found,states = extend(states,12)
        values = {t for mask,t in found if mask == 0}
        print(f"Z={z}, states={len(found)}, returning I counts={sorted(values)}")
        assert values == expected[z]
        old.append(found)
    assert old[8] == old[10]
    states = {(0,0)}
    for z in range(3):
        found,states = extend(states,None)
        assert ((0,0) in found) == (z == 0)
        print(f"Z={z}, unrestricted states={len(found)}")


def exact_cover(n):
    """Build a finite board and count covers from the highest free bit."""
    full = (1 << (4*n)) - 1
    candidates = [[] for _ in range(4*n)]
    for piece,z in MOVES:
        for x in range(n):
            item = piece << (4*x)
            if item <= full:
                candidates[item.bit_length()-1].append((item,z))

    @lru_cache(None)
    def rec(left):
        if not left:
            return {0:1}
        counts = {}
        for item,z in candidates[left.bit_length()-1]:
            if left & item == item:
                for j,c in rec(left ^ item).items():
                    counts[j+z] = counts.get(j+z,0)+c
        return counts

    return rec(full)


def allowed(n,z):
    if (n-z) % 3:
        return False
    if z == 0:
        return True
    if z in (1,2):
        return False
    return n-z >= (6 if z in (3,5) or z >= 6 and z % 2 == 0 else 9)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    assert len(MOVES) == 16
    frontier_check()
    reference = [0,0,3,0,0,13,0,0,73,0,8,437,2,112,2687,74,1242,16861]
    for n in range(1,31):
        ways = exact_cover(n)
        assert set(ways) == {z for z in range(n+1) if allowed(n,z)}
        if n <= len(reference):
            assert sum(ways.values()) == reference[n-1]
    print("Period certificate and exact covers through width 30 passed.")
