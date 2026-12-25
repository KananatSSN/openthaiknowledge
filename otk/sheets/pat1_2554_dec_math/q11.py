"""ข้อ 11 — the numbers of bags are whole. The most A bags is 18 (with y = 23 or 24), so 40·18 + 24B = 750 and B = 1.25.

The item is defective: none of its four choices is right, and the key prints (1.25). With real x and y, A alone already gives
750 at (18.75, 22.5). ``top`` is the 750. ``check`` finds B by bisection on the largest income."""
from fractions import Fraction

PARAMS = {'top': 750}
ANSWER = Fraction(5, 4)
VARIANTS = [{'top': 840}, {'top': 960}, {'top': 1200}]


def solve(top):
    # each point (x, y) allows B up to (top − 40x)/y; the largest income is top when the strictest one is met exactly
    bags = [(x, y) for x in range(31) for y in range(1, 51) if 40 <= 2 * x + y <= 60 and 105 <= 2 * x + 3 * y <= 150]
    return min(Fraction(top - 40 * x, y) for x, y in bags)


def check(top):
    bags = []
    for x in range(61):
        for y in range(61):
            if 40 <= 2 * x + y and 2 * x + y <= 60 and 105 <= 2 * x + 3 * y and 2 * x + 3 * y <= 150:
                bags.append((x, y))
    lo, hi = 0.0, 1000.0
    for _ in range(100):
        B = (lo + hi) / 2
        lo, hi = (B, hi) if max(40 * x + B * y for x, y in bags) < top else (lo, B)
    return lo
