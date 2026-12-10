"""ข้อ 18 — 8 uses 7 matches; 4 uses 4, 7 uses 3 and 1 uses 2, so removing 3 matches gives only 4, not 7 or 1 (option 3 is the wrong statement).

Each option is (matches removed, digits claimed). The answer is the 1-based false option. ``check`` counts segments from the seven-segment table for each digit."""

PARAMS = {'opts': [(1, [0, 6, 9]), (2, [3, 2, 5]), (3, [4, 7, 1])]}
ANSWER = 3
VARIANTS = [{'opts': [(1, [0, 6, 9]), (3, [4, 7, 1]), (2, [3, 2, 5])]}, {'opts': [(1, [0, 6, 7]), (2, [3, 2, 5]), (3, [4])]}, {'opts': [(4, [7]), (5, [1]), (3, [4, 1])]}]


def solve(opts=[(1, [0, 6, 9]), (2, [3, 2, 5]), (3, [4, 7, 1])]):
    seg = {0: 6, 1: 2, 2: 5, 3: 5, 4: 4, 5: 5, 6: 6, 7: 3, 8: 7, 9: 6}
    bad = [i + 1 for i, (k, ds) in enumerate(opts) if any(seg[d] != 7 - k for d in ds)]
    return bad[0] if len(bad) == 1 else None


def check(opts=[(1, [0, 6, 9]), (2, [3, 2, 5]), (3, [4, 7, 1])]):
    lit = {0: "abcefg", 1: "cf", 2: "acdeg", 3: "acdfg", 4: "bcdf", 5: "abdfg", 6: "abdefg", 7: "acf", 8: "abcdefg", 9: "abcdfg"}
    bad = []
    for i, (k, ds) in enumerate(opts):
        if not all(set(lit[d]) <= set(lit[8]) and len(lit[8]) - len(lit[d]) == k for d in ds):
            bad.append(i + 1)
    return bad[0] if len(bad) == 1 else None
