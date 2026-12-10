"""ข้อ 11 — the differences are 60 − 7 = 53, 20 − 13 = 7 and 40 − 5 = 35 ขีด, so 13 ขีด and 2 kg are closest (option 2).

Each option is a pair of weights as (kilograms, ขีด). The answer is the 1-based option whose two weights differ least. ``check`` counts the ขีด between them one at a time."""

PARAMS = {'opts': [((6, 0), (0, 7)), ((0, 13), (2, 0)), ((0, 5), (4, 0))]}
ANSWER = 2
VARIANTS = [{'opts': [((1, 0), (0, 7)), ((0, 13), (2, 0)), ((0, 5), (4, 0))]}, {'opts': [((6, 0), (0, 7)), ((0, 3), (2, 0)), ((0, 5), (1, 0))]}, {'opts': [((0, 13), (2, 0)), ((6, 0), (0, 7)), ((0, 5), (4, 0))]}]


def solve(opts=[((6, 0), (0, 7)), ((0, 13), (2, 0)), ((0, 5), (4, 0))]):
    d = [abs((10 * a[0] + a[1]) - (10 * b[0] + b[1])) for a, b in opts]
    return d.index(min(d)) + 1 if d.count(min(d)) == 1 else None


def check(opts=[((6, 0), (0, 7)), ((0, 13), (2, 0)), ((0, 5), (4, 0))]):
    d = []
    for a, b in opts:
        lo, hi = sorted((10 * a[0] + a[1], 10 * b[0] + b[1]))
        k = 0
        while lo + k < hi:
            k += 1
        d.append(k)
    for i, x in enumerate(d):
        if all(x < y for j, y in enumerate(d) if j != i):
            return i + 1
    return None
