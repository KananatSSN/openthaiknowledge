"""ข้อ 2 — 1 fails at x = y = −1. 2 and 4 say "false" of true sentences. In 3 no x has x + y = 1 for every y: right.

``U`` is the universe. The answer lists the right choices. ``check`` uses the largest and smallest members."""
PARAMS = {'U': (-1, 0, 1)}
ANSWER = (3,)
VARIANTS = [{'U': (0, 1, 2)}, {'U': (1,)}, {'U': (-3, -2)}]


def solve(U):
    right = (all(x + y + 2 > 0 for x in U for y in U), not all(any(x + y >= 0 for y in U) for x in U),
             not any(all(x + y == 1 for y in U) for x in U), not any(x + y > 1 for x in U for y in U))
    return tuple(i for i, r in enumerate(right, 1) if r)


def check(U):
    lo, hi = min(U), max(U)
    # one value of y only can make x + y = 1 for all y
    right = (2 * lo + 2 > 0, lo + hi < 0, not (lo == hi and 1 - lo in U), 2 * hi <= 1)
    return tuple(i for i, r in enumerate(right, 1) if r)
