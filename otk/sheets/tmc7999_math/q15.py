"""ข้อ 15 — With u = x² − 7x the right side is (u + 10)(u + 12) + 1 = (u + 11)², and x² − 7x + 11 = 0 has two roots.

``check`` counts the points where the least value of y between neighbouring turning points is 0; c is the 1."""
PARAMS = {'c': 1}
ANSWER = 2
VARIANTS = [{'c': 0}, {'c': 2}]


def solve(c=1):
    # (u + 11)² = 1 − c, and x² − 7x + 11 = v has 0, 1 or 2 roots
    if c > 1:
        return 0
    roots = {(1 - c) ** 0.5, -(1 - c) ** 0.5}
    return sum(2 if 5 + 4 * v > 0 else 1 if 5 + 4 * v == 0 else 0 for v in roots)


def check(c=1):
    def f(x):
        return (x - 5) * (x - 4) * (x - 3) * (x - 2) + c
    def turn(lo, hi, sign):
        for _ in range(300):
            a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (lo, b) if sign * f(a) < sign * f(b) else (a, hi)
        return f(lo)
    low1, high, low2 = turn(2.0, 3.0, 1), turn(3.0, 4.0, -1), turn(4.0, 5.0, 1)
    heights = [1, low1, high, low2, 1]                      # far left, turning points, far right
    signs = [0 if abs(h) < 1e-9 else 1 if h > 0 else -1 for h in heights]
    return signs.count(0) + sum(a * b < 0 for a, b in zip(signs, signs[1:]))

