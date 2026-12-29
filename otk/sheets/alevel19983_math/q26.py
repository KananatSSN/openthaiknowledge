"""ข้อ 26 — The ellipse has semi-axes 10√13 and 12, so c² = 1300 − 144 = 34² and the pins are 68 cm apart.

``length2`` is the square of the board's length, 5200. ``check`` makes the string reach the top."""
import math

PARAMS = {'width': 24, 'length2': 5200}
ANSWER = 68
VARIANTS = [{'width': 6, 'length2': 100}, {'width': 10, 'length2': 676}, {'width': 20}]


def solve(width=24, length2=5200):
    return math.sqrt(length2 - width ** 2)


def check(width=24, length2=5200):
    a, b = math.sqrt(length2) / 2, width / 2
    lo, hi = 0.0, a                              # string 2a from pin to (0, b) to pin
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if 2 * math.hypot(mid, b) < 2 * a else (lo, mid)
    return 2 * lo
