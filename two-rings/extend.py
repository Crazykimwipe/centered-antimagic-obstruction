"""Complete any order-four normal antimagic core. Input/output are CSV grids."""
import argparse
import csv
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
EXAMPLE = [[6, 3, 10, 16], [8, 12, 1, 15], [9, 5, 14, 4], [7, 11, 13, 2]]


def diagonal_sums(board):
    n = len(board)
    return (sum(row[i] for i, row in enumerate(board)),
            sum(row[n-i-1] for i, row in enumerate(board)))


def line_sums(board):
    return [*map(sum, board), *map(sum, zip(*board)), *diagonal_sums(board)]


def key(sums):
    return ",".join(map(str, sorted(sums)))


def frame(row_sums, col_sums, diagonals, tables):
    # Each row of R corresponds to a core row, each column of S to a core column.
    right = tables["right"][key(row_sums)]
    bottom = tables["bottom"][key(col_sums)]
    corner = tables["corner"][key(diagonals)]
    rrank = sorted(row_sums)
    crank = sorted(col_sums)
    right = [right[rrank.index(x)] for x in row_sums]
    bottom = [[row[crank.index(x)] for x in col_sums] for row in bottom]
    if diagonals[0] > diagonals[1]:
        corner = [row[::-1] for row in corner]
    return right, bottom, corner


def complete(core, tables):
    if len(core) != 4 or any(len(row) != 4 for row in core):
        raise ValueError("Expected a 4 by 4 CSV grid")
    if sorted(x for row in core for x in row) != list(range(1, 17)):
        raise ValueError("Use each label from 1 through 16 once")
    sums = sorted(line_sums(core))
    if sums != list(range(sums[0], sums[0]+10)):
        raise ValueError("The ten line sums must be distinct consecutive integers")
    invert = sums[0] == 30
    if invert:
        core = [[17-x for x in row] for row in core]
    right, bottom, corner = frame(list(map(sum, core)), list(map(sum, zip(*core))),
                                  diagonal_sums(core), tables)
    shifted = [[v+24 for v in row] for row in core]
    packed = [a+b for a, b in zip(shifted+bottom, right+corner)]
    order = [4, 5, 0, 1, 2, 3, 6, 7]
    result = [[packed[i][j] for j in order] for i in order]
    return [[65-x for x in row] for row in result] if invert else result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("core", nargs="?", type=Path, help="4x4 CSV using 1..16 (default: Kurchan's example)")
    options = parser.parse_args()
    board = EXAMPLE
    if options.core:
        with options.core.open(newline="", encoding="utf-8-sig") as source:
            board = [list(map(int, row)) for row in csv.reader(source)]
    tables = json.loads((HERE/"blocks.json").read_text())
    csv.writer(sys.stdout, lineterminator="\n").writerows(complete(board, tables))
