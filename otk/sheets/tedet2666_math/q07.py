"""ข้อ 7 — 23.1 + 15.9 + 47 + 12.4 + 6.5 = 104.9. The answer is the option number.

``check`` counts the drops of one size together; m lists the drops of the mother."""
PARAMS = {'m': (4, 7, 0)}
ANSWER = 4
VARIANTS = [{'m': (4, 5, 0)}]


def solve(m=(4, 7, 0)):
    drops = ((2, 3, 1), (1, 5, 9), m, (1, 2, 4), (0, 6, 5))
    return (93800, 102900, 103000, 104900, 105100).index(sum(10000 * a + 1000 * b + 100 * c for a, b, c in drops)) + 1


def check(m=(4, 7, 0)):
    large, middle, small = (sum(v) for v in zip((2, 3, 1), (1, 5, 9), m, (1, 2, 4), (0, 6, 5)))
    litres, rest = divmod(100 * large + 10 * middle + small, 10)
    return {(93, 8): 1, (102, 9): 2, (103, 0): 3, (104, 9): 4, (105, 1): 5}.get((litres, rest))

