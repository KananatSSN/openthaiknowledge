"""ข้อ 2 — per rai: cost 0.2x + 4 + 300/x, price 600 − 2x, transport 24; for x rai the monthly profit is
P = x(600 − 2x − 0.2x − 4 − 300/x − 24) = 572x − 2.2x² − 300, largest at x = 572/4.4 = 130 rai.

The answer is x. ``check`` evaluates P at every whole x from 1 to 1000.
"""

PARAMS = {"a": 600.0}
ANSWER = 130.0
VARIANTS = [{"a": 380.0}, {"a": 820.0}, {"a": 314.0}]
TOL = 1e-9


def solve(a=600.0):
    return (a - 28) / 4.4


def check(a=600.0):
    def profit(x):
        return x * (a - 2 * x - (0.2 * x + 4 + 300 / x) - 24)

    return float(max(range(1, 1001), key=profit))
