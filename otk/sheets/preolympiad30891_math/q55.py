"""ข้อ 55 — −x² − 2x + 3 = 0 gives x = 1 or −3, which differ by 4.

4(1 + x)² − 5(x² + 2x) = c. ``check`` substitutes u = (x + 1)²."""
import math

PARAMS = {'c': 1}
ANSWER = 4
VARIANTS = [{'c': 4}, {'c': -4}, {'c': 0}]


def solve(c=1):
    return math.sqrt(4 + 4 * (4 - c))            # x² + 2x + (c − 4) = 0


def check(c=1):
    # x² + 2x = u − 1, so 4u − 5(u − 1) = c and u = 5 − c; the roots are −1 ± √u
    r = math.sqrt(5 - c)
    for x in (-1 - r, -1 + r):
        assert math.isclose(4 * (1 + x) ** 2 - 5 * (x * x + 2 * x), c, abs_tol=1e-9)
    return (-1 + r) - (-1 - r)
