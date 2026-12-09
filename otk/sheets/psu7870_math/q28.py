"""ข้อ 28 — the hexagon has the x-axis and y = 5 as opposite sides, so its other four sides have slopes ±√3: the product is 9.

The answer is m₁m₂m₃m₄. ``h`` is the top line's height (the answer does not depend on it). ``solve`` uses tan 60°; ``check`` builds the
hexagon and measures the slopes."""

PARAMS = {'h': 5.0}
ANSWER = 9.0
VARIANTS = [{'h': 1.0}, {'h': 3.0}, {'h': 10.0}]
TOL = 1e-9


def solve(h=5.0):
    import math
    return math.tan(math.pi / 3) ** 2 * math.tan(2 * math.pi / 3) ** 2


def check(h=5.0):
    import math
    s = h / math.sqrt(3)
    P = [(0.0, 0.0), (s, 0.0), (1.5 * s, h / 2), (s, h), (0.0, h), (-0.5 * s, h / 2)]
    prod = 1.0
    for (x1, y1), (x2, y2) in zip(P, P[1:] + P[:1]):
        if abs(y2 - y1) > 1e-12:
            prod *= (y2 - y1) / (x2 - x1)
    return prod
