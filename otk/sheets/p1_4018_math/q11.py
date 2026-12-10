"""ข้อ 11 — the differences are 20 − 5 = 15, 15 − 10 = 5 and 20 − 10 = 10 ขีด, so 2 kg of fish and 5 ขีด of minced chicken differ most (option 1).

Each option is a pair of weights as (kilograms, ขีด). The answer is the 1-based option whose two weights differ most. ``check`` counts the ขีด between them one at a time."""

PARAMS = {'opts': [((2, 0), (0, 5)), ((0, 15), (1, 0)), ((2, 0), (0, 10))]}
ANSWER = 1
VARIANTS = [{'opts': [((2, 0), (0, 15)), ((0, 15), (1, 0)), ((2, 0), (0, 10))]}, {'opts': [((2, 0), (0, 5)), ((0, 35), (1, 0)), ((2, 0), (0, 10))]}, {'opts': [((0, 15), (1, 0)), ((2, 0), (0, 5)), ((2, 0), (0, 10))]}]


def solve(opts=[((2, 0), (0, 5)), ((0, 15), (1, 0)), ((2, 0), (0, 10))]):
    d = [abs((10 * a[0] + a[1]) - (10 * b[0] + b[1])) for a, b in opts]
    return d.index(max(d)) + 1 if d.count(max(d)) == 1 else None


def check(opts=[((2, 0), (0, 5)), ((0, 15), (1, 0)), ((2, 0), (0, 10))]):
    d = []
    for a, b in opts:
        lo, hi = sorted((10 * a[0] + a[1], 10 * b[0] + b[1]))
        k = 0
        while lo + k < hi:
            k += 1
        d.append(k)
    for i, x in enumerate(d):
        if all(x > y for j, y in enumerate(d) if j != i):
            return i + 1
    return None
