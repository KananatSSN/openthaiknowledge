"""ข้อ 23 — c = 1 and the slope at 1 is −1, so a = −3 and b = 2.

``check`` tries whole a, b and c: the difference must have a double root."""
PARAMS = {'x': 1}
ANSWER = 2
VARIANTS = [{'x': 2}, {'x': 3}]


def solve(x=1):
    # c = x, slope c − 2x = −x, a = −3x, b = 2x²
    return 2 * x * x


def check(x=1):
    out, = [b for a in range(-30, 31) for b in range(-30, 31) for c in range(-30, 31)
            if x * x + a * x + b == 0 == c * x - x * x and (a - c) ** 2 == 8 * b]
    return out
