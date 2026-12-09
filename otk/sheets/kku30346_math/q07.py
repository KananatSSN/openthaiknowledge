"""ข้อ 7 — laps of 3 and 5 minutes run in opposite directions meet when their fractions add to one lap: t = 1/(1/3 + 1/5) = 15/8 =
1.875 minutes.

The answer is the time. ``check`` bisects on the gap between the runners."""

PARAMS = {'a': 3, 'b': 5}
ANSWER = 1.875
VARIANTS = [{'b': 6}, {'a': 4}, {'a': 2, 'b': 10}]
TOL = 1e-9


def solve(a=3, b=5):
    return 1 / (1 / a + 1 / b)


def check(a=3, b=5):
    lo, hi = 0.0, float(a * b)
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m / a + m / b < 1 else (lo, m)
    return lo
