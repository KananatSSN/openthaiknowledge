"""ข้อ 4 — for x < 7, |x − 7| = 7 − x, so (x² − 49 − (x − 7))/(x − 7) = x + 7 − 1 → 13.

The answer is the left limit at a of (x² + |x − a| − a²)/(x − a), which is 2a − 1. ``check`` evaluates just left of a."""

PARAMS = {'a': 7}
ANSWER = 13
VARIANTS = [{'a': 2}, {'a': 10}, {'a': -3}]


def solve(a=7):
    return 2 * a - 1


def check(a=7):
    v = sum((x * x + abs(x - a) - a * a) / (x - a) for x in (a - 1e-7, a - 2e-7)) / 2
    return int(round(v)) if abs(v - round(v)) < 1e-5 else v
