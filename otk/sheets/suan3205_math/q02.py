"""ข้อ 2 — the fewest piles of equal size use ห.ร.ม.(70, 210, 1155) = 35 fruits a pile.

The answer is the pile size. ``check`` tries sizes from the largest down."""

PARAMS = {'n': (70, 210, 1155)}
ANSWER = 35
VARIANTS = [{'n': (70, 210, 1120)}, {'n': (60, 90, 150)}, {'n': (48, 72)}]


def solve(n=(70, 210, 1155)):
    import math
    return math.gcd(*n)


def check(n=(70, 210, 1155)):
    return next(d for d in range(min(n), 0, -1) if all(x % d == 0 for x in n))
