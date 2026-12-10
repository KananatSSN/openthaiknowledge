"""ข้อ 24 — the cone of item 23: r = 8, h = 8√15, V = π·64·8√15/3 = 512π√15/3.

The answer is the volume. ``solve`` uses the formula; ``check`` stacks thin discs."""

PARAMS = {'R': 32, 'parts': 4}
ANSWER = 512 * 3.141592653589793 * 15 ** 0.5 / 3
VARIANTS = [{'parts': 2}, {'R': 20}, {'R': 36, 'parts': 3}]
TOL = 1e-6
NOTE = 'Choices 2 and 3 are printed the same (256π√15/3); the answer is choice 1.'


def solve(R=32, parts=4):
    import math
    r = R / parts
    h = (R * R - r * r) ** 0.5
    return math.pi * r * r * h / 3


def check(R=32, parts=4):
    import math
    r = R / parts
    h = math.sqrt(R * R - r * r)
    n = 200000
    dz = h / n
    return sum(math.pi * (r * (1 - (i + 0.5) / n)) ** 2 * dz for i in range(n))
