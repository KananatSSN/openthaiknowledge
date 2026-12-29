"""ข้อ 17 — (x + y)² = 1 is x + y = 1 or x + y = −1.

``check`` solves for y at several x."""
PARAMS = {'k': 2}                               # x² + y² + kxy − 1 = 0
ANSWER = '3'
VARIANTS = [{'k': 0}, {'k': 1}]


def solve(k=2):
    return '1' if k == 0 else '3' if k == 2 else '4' if k < 2 else None


def check(k=2):
    def ys(x):
        d = k * k * x * x - 4 * (x * x - 1)
        return [(-k * x - d ** 0.5) / 2, (-k * x + d ** 0.5) / 2] if d >= 0 else []
    if not ys(1000):                            # closed
        r = {round(x * x + y * y, 9) for x in (0, 0.3, 0.8) for y in ys(x)}
        return '1' if len(r) == 1 else '4'
    a, b, c = ys(0), ys(1), ys(2)
    if any(abs(p - 2 * q + r) > 1e-9 for p, q, r in zip(a, b, c)):
        return None
    return '3' if abs((b[0] - a[0]) - (b[1] - a[1])) < 1e-9 else '2'
