"""Exact checks of the two readings of A376181, followed by diagnostics."""
from bisect import bisect_left
from math import sqrt


def fill_square(size):
    grid = [[0] * size for _ in range(size)]
    grid[0][0] = 1
    order = [(i, r-i) for r in range(size) for i in range(r+1)]
    side, label = 1, 2
    while side < size:
        i, j = order[label-2]
        width = grid[i][j]
        assert width > 0
        end = min(size, side+width)
        for i in range(end):
            for j in range(side if i < side else 0, end):
                grid[i][j] = label
        side = end
        label += 1
    return [grid[i][j] for i, j in order]


def diagonal_reading(size):
    sides = [1]
    result = []
    for r in range(1, size+1):
        for i in range(1, r+1):
            label = bisect_left(sides, max(i, r+1-i)) + 1
            assert label <= len(sides)
            sides.append(sides[-1] + label)
            result.append(label)
    return result, sides


def main():
    a, sides = diagonal_reading(1000)
    assert a[:30] == [1,2,2,3,2,3,3,3,3,3,4,3,3,3,4,4,4,3,3,4,4,5,4,4,3,4,4,5,5,5]
    assert fill_square(300) == a[:300*301//2]
    for k, side in enumerate(sides):
        if side > 1000:
            break
        assert a[side*(side+1)//2-1] == k+1
    print("A376181: 45150 direct cells and all side endpoints through 1000 passed.")
    beta = sqrt(3)-1
    c = beta/2
    integral = 2*(1-2**(-1-beta))/(1+beta)
    C = 2**(1+c)*integral/(2+beta)
    A = C**(1/(1+beta))
    print("Finite ratios (diagnostic, no tolerance assertions)")
    for r in (100, 300, 1000):
        n = r*(r+1)//2
        print(n, (sides[n]-1)/n**(1+c), max(a[:n])/n**c)
    print("Limits", A, 2**c*A**(-beta))


if __name__ == "__main__":
    main()
