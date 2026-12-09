"""ข้อ 5 — กำไร P = R − C, R = 200x − 3x², C = 75 + 80x − x²: P = −2x² + 120x − 75, P′ = 0 at x = 30, P(30) = 1725.

The answer is (x, P) = (30, 1725). ``check`` scans the integers 0…1000.
"""

PARAMS = {"r1": 200.0, "r2": 3.0, "c0": 75.0, "c1": 80.0, "c2": 1.0}
ANSWER = (30.0, 1725.0)
VARIANTS = [{"r1": 240.0}, {"c1": 40.0}, {"r2": 4.0, "c0": 10.0}]
TOL = 1e-9


def _profit(r1, r2, c0, c1, c2, x):
    return r1 * x - r2 * x * x - (c0 + c1 * x - c2 * x * x)


def solve(r1=200.0, r2=3.0, c0=75.0, c1=80.0, c2=1.0):
    x = (r1 - c1) / (2 * (r2 - c2))
    return (x, _profit(r1, r2, c0, c1, c2, x))


def check(r1=200.0, r2=3.0, c0=75.0, c1=80.0, c2=1.0):
    x = max(range(1001), key=lambda n: _profit(r1, r2, c0, c1, c2, n))
    return (float(x), _profit(r1, r2, c0, c1, c2, x))
