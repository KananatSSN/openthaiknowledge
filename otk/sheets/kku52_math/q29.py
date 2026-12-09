"""ข้อ 29 — |y| = |x| + 3 ≥ 3: the range is (−∞, −3] ∪ [3, ∞).

The answer is the range as pieces (lo, hi), None for infinity. ``check`` samples x."""

PARAMS = {'c': 3}
ANSWER = ((None, -3), (3, None))
VARIANTS = [{'c': 1}, {'c': 5}, {'c': 10}]


def solve(c=3):
    return ((None, -c), (c, None))


def check(c=3):
    ys = sorted({s * (abs(x) / 4 + c) for x in range(-400, 401) for s in (1, -1)})
    neg_top = max(y for y in ys if y < 0)
    pos_bot = min(y for y in ys if y > 0)
    return ((None, round(neg_top)), (round(pos_bot), None))
