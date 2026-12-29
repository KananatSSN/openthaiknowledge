"""ข้อ 47 — the line passes through (12, 5) and (0, −3), so y(15) = 7 thousand.

``check`` fits a line to data with that mean and reads it at the income."""
PARAMS = {'x': 15}                              # thousands of baht
ANSWER = 7000
VARIANTS = [{'x': 18}, {'x': 9}]


def solve(x=15):
    return 1000 * (-3 + 8 * x / 12)


def check(x=15):
    m = next(k / 3 for k in range(1, 60) if 5 == 12 * k / 3 - 3)
    xs = (6, 9, 12, 15, 18)
    ys = [m * t - 3 + e for t, e in zip(xs, (1, -2, 2, -2, 1))]     # scatter that leaves the line as it is
    n, sx, sy = 5, sum(xs), sum(ys)
    b = (n * sum(p * q for p, q in zip(xs, ys)) - sx * sy) / (n * sum(p * p for p in xs) - sx * sx)
    return 1000 * (sy / n + b * (x - sx / n))
