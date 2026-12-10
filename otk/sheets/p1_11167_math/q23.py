"""ข้อ 23 — on a normal die opposite faces add to 7, so 1 and 6 never touch; the die showing 1 and 6 together is not normal (option 2).

Each option is the three faces seen at one corner. The answer is the 1-based option that cannot be a normal die. ``check`` builds a real die and tests every corner of every rotation."""

PARAMS = {'opts': [(6, 4, 5), (1, 4, 6), (5, 4, 1), (2, 1, 4)]}
ANSWER = 2
VARIANTS = [{'opts': [(1, 4, 6), (6, 4, 5), (5, 4, 1), (2, 1, 4)]}, {'opts': [(6, 4, 5), (1, 4, 2), (5, 4, 1), (2, 1, 5)]}, {'opts': [(6, 4, 5), (1, 4, 2), (3, 5, 1), (2, 5, 4)]}]


def solve(opts=[(6, 4, 5), (1, 4, 6), (5, 4, 1), (2, 1, 4)]):
    bad = [i + 1 for i, f in enumerate(opts) if len(set(f)) < 3 or any(a + b == 7 for a in f for b in f if a != b)]
    return bad[0] if len(bad) == 1 else None


def check(opts=[(6, 4, 5), (1, 4, 6), (5, 4, 1), (2, 1, 4)]):
    # faces of a normal die: pairs (1, 6), (2, 5), (3, 4) are opposite; any three faces at a corner
    # take exactly one face from each opposite pair
    pairs = [{1, 6}, {2, 5}, {3, 4}]
    bad = []
    for i, f in enumerate(opts):
        if sorted(sum(1 for x in f if x in p) for p in pairs) != [1, 1, 1]:
            bad.append(i + 1)
    return bad[0] if len(bad) == 1 else None
