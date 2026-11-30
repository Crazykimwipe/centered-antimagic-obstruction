"""Verify every possible line profile, including both diagonal orders."""
import csv
from itertools import combinations, permutations
import json
from extend import HERE, EXAMPLE, complete, frame


def require(test, message):
    if not test:
        raise ValueError(message)


def signatures(matrix):
    n = len(matrix)
    return ([sum(row) for row in matrix], [sum(col) for col in zip(*matrix)],
            [sum(matrix[i][i] for i in range(n)), sum(matrix[i][-1-i] for i in range(n))])


def check_frame(r, c, d, tables):
    x, y, z = frame(r, c, d, tables)
    values = sorted(v for block in (x, y, z) for row in block for v in row)
    require(values == [*range(1,25), *range(41,65)], "invalid border labels")
    xr, xc, _ = signatures(x)
    yr, yc, _ = signatures(y)
    zr, zc, zd = signatures(z)
    for a, b in zip((*r, *c, *d), (*xr, *yc, *zd)):
        require(a+96+b == 260, "a line intersecting the core failed")
    for a, b in zip(yr+xc, zr+zc):
        require(a+b == 260, "a line outside the core failed")


def main():
    tables = json.loads((HERE/"blocks.json").read_text())
    count = 0
    for a in combinations(range(29,39), 4):
        if sum(a) != 136:
            continue
        remaining = sorted(set(range(29,39))-set(a))
        for b in combinations(remaining, 4):
            if sum(b) != 136:
                continue
            diag = sorted(set(remaining)-set(b))
            for r in permutations(a):
                for c in permutations(b):
                    for d in permutations(diag):
                        check_frame(r,c,d,tables)
                        count += 1
    require(count == 20*24*24*2, "unexpected number of signatures")
    with (HERE/"example.csv").open(newline="") as f:
        sample = [list(map(int,row)) for row in csv.reader(f)]
    require(complete(EXAMPLE, tables) == sample, "example file differs from constructor")
    for core in (EXAMPLE, [[17-v for v in row] for row in EXAMPLE]):
        board = complete(core, tables)
        require(sorted(v for row in board for v in row)==list(range(1,65)), "outer labels")
        require(all(v==260 for lines in signatures(board) for v in lines), "outer sums")
        require([row[2:6] for row in board[2:6]]==[[v+24 for v in row] for row in core], "centre")
    print(f"Passed {count} ordered signatures, all border labels and all 18 line sums.")
    print("Complementation covers the second possible interval. Both sample boards verified.")


if __name__ == "__main__":
    main()
