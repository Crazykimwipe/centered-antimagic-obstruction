"""Finite cross-checks for the two identities in the proof; standard library only."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import lcm


def lines(indices):
    rows = [[(r, c) for c in indices] for r in indices]
    columns = list(zip(*rows))
    diagonals = [list(zip(indices, indices)), list(zip(indices, reversed(indices)))]
    return rows, columns, diagonals


def counts(groups):
    return Counter(cell for group in groups for cell in group)


def check_geometry(n):
    rows, cols, diagonals = lines(range(n))
    ir, ic, idiag = lines(range(1, n - 1))
    four_sides = [rows[0], rows[-1], cols[0], cols[-1]]
    # Compare coefficients of every cell on both sides for an arbitrary array.
    left = counts(ir + ic + idiag + four_sides)
    right = counts(ir + rows + diagonals)
    if left != right:
        raise ValueError(f"Cell incidence mismatch at order {n}")


def check_antimagic_means(m):
    size = 2*m + 2
    # Offset the interval to start at zero. Twice the mean shifts by an even integer.
    total = size*(size - 1)//2
    for a, b in combinations(range(size), 2):
        r, rem = divmod(total-a-b, 2*m)
        if rem == 0 and abs(a+b-2*r) != m+1:
            raise ValueError(f"Diagonal difference fails at {m=}, diagonals {a,b}")


def check_translations(m):
    n = m+2
    magic = n*(n*n+1)//2
    for t in range(n*n-m*m+1):
        r = m*(2*t+m*m+1)//2
        inner = m*r
        low, rem = divmod(inner+m*magic-(m+1)*(2*m+1), 2*(m+1))
        if rem == 0 and low <= r <= low+2*m+1:
            raise ValueError(f"Necessary aggregate conditions compatible at {m=}, {t=}")


def rational_border(core):
    m = len(core)
    diag1 = sum(row[i] for i, row in enumerate(core))
    diag2 = sum(row[-1-i] for i, row in enumerate(core))
    magic = Fraction(sum(map(sum, core))+diag1+diag2, m)
    top = [0]*(m+2)
    bottom = [magic-diag2] + [0]*m + [magic-diag1]
    top[1] = magic
    left = [magic-bottom[0]] + [0]*(m-1)
    for c, col in enumerate(zip(*core), 1):
        bottom[c] = magic-sum(col)-top[c]
    board = [top]
    for i, row in enumerate(core):
        board.append([left[i], *row, magic-left[i]-sum(row)])
    board.append(bottom)
    rows, cols, diagonals = lines(range(m+2))
    for line in rows+cols+diagonals:
        if sum(board[r][c] for r, c in line) != magic:
            raise ValueError("Rational border failed a line")
    if any(board[i+1][j+1] != core[i][j] for i in range(m) for j in range(m)):
        raise ValueError("Rational border changed the core")
    return board


if __name__ == "__main__":
    for order in range(3, 65):
        check_geometry(order)
    for inner_order in range(2, 129):
        check_antimagic_means(inner_order)
        check_translations(inner_order)
    # The order-four antimagic example from Kurchan's chapter (sum range 29..38).
    example = [[6, 3, 10, 16], [8, 12, 1, 15], [9, 5, 14, 4], [7, 11, 13, 2]]
    rows, cols, diags = lines(range(4))
    sums = sorted(sum(example[r][c] for r, c in line) for line in rows+cols+diags)
    if sums != list(range(29, 39)):
        raise ValueError("Example is not antimagic")
    bordered = rational_border(example)
    if lcm(*(value.denominator for row in bordered for value in row)) != 4:
        raise ValueError("Expected common denominator four")
    for m in range(1, 33):
        rational_border([[i*i-3*j+2*i*j for j in range(m)] for i in range(m)])
    print("All cell coefficients agree for outer orders 3..64.")
    print("All diagonal pairs and admissible label shifts checked for inner orders 2..128.")
    print("Exact rational borders passed, including denominator 4 for Kurchan's example.")
