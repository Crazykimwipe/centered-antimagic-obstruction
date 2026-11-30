"""Regenerate all 31 blocks from their target line sums (Python standard library)."""
from itertools import combinations, permutations
import json
from extend import HERE, key

def block(values, row_targets, col_targets, diag=None):
    # Try unordered row partitions first. Match the bottom two rows to the
    # missing column sums of the top two; keep diagonals in the key when needed.
    groups = {s: [frozenset(g) for g in combinations(values, 4) if sum(g) == s]
              for s in set(row_targets)}
    def signature(a, b, first):
        cols = tuple(x+y for x, y in zip(a, b))
        if diag:
            i = 0 if first else 2
            return cols + (a[i]+b[i+1], a[3-i]+b[2-i])
        return cols
    targets = tuple(col_targets) + tuple(diag or ())
    for g in groups[row_targets[0]]:
        for h in groups[row_targets[1]]:
            if g & h:
                continue
            rem = frozenset(values)-g-h
            first = {tuple(t-x for t, x in zip(targets, signature(a, b, True))): (a, b)
                     for a in permutations(sorted(g)) for b in permutations(sorted(h))}
            for j in groups[row_targets[2]]:
                if not j <= rem:
                    continue
                last = rem-j
                if sum(last) != row_targets[3]:
                    continue
                for c in permutations(sorted(j)):
                    for d in permutations(sorted(last)):
                        key = signature(c, d, False)
                        if key in first:
                            return [*first[key], c, d]
    raise ValueError('No block with these constraints')


def pairs(start):
    return [n for i in range(start, start+8) for n in (i,65-i)]


def generate():
    interval = set(range(29,39))
    profiles = [(r,c,sorted(interval-set(r)-set(c)))
                for r in combinations(sorted(interval),4) if sum(r)==136
                for c in combinations(sorted(interval-set(r)),4) if sum(c)==136]
    result = {"right": {}, "bottom": {}, "corner": {}}
    for group in sorted({r for r,c,d in profiles}):
        target = [164-g for g in group]
        result["right"][key(group)] = block(pairs(1), target, [130]*4)
        transposed = block(pairs(9), target, [131,129,130,130])
        result["bottom"][key(group)] = list(zip(*transposed))
    for diag in sorted({tuple(d) for r,c,d in profiles}):
        result["corner"][key(diag)] = block(pairs(17), [129,131,130,130], [130]*4, [164-x for x in diag])
    return result


if __name__ == "__main__":
    generated = json.loads(json.dumps(generate()))
    if generated != json.loads((HERE/"blocks.json").read_text()):
        raise ValueError("Regenerated blocks differ from the published table")
    print("Regenerated all 31 blocks exactly.")
