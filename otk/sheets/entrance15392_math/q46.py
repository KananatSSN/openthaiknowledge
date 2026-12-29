"""ข้อ 46 — 32 − 8 + k = 24 gives k = 0; y = (x² − 1)² + 3 is least at x = ±1.

``check`` finds k from the slope and searches for low points."""
PARAMS = {'c': 4}
ANSWER = 3
VARIANTS = [{'c': 7}]


def solve(c=4):
    return c - 1


def check(c=4):
    k = next(k for k in range(-50, 51) if 4 * 2 ** 3 - 4 * 2 + k == 24)
    y = [x ** 4 - 2 * x * x + k * x + c for x in (j / 100 for j in range(-300, 301))]
    low = {b for a, b, d in zip(y, y[1:], y[2:]) if b < a and b < d}
    return min(low) if max(low) - min(low) < 1e-9 else None
