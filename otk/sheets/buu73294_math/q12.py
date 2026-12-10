"""ข้อ 10 — (x² − 4)/(2x − 4) = (x + 2)/2 → 2 at x = 2; continuity needs k − 2 = 2, so k = 4.

The answer is k for (x² − a²)/(2x − 2a) (x ≠ a), k − x at a. ``check`` evaluates near a."""

PARAMS = {'a': 2}
ANSWER = 4
VARIANTS = [{'a': 3}, {'a': -1}, {'a': 5}]


def solve(a=2):
    return 2 * a


def check(a=2):
    from otk.sheets.buu73217_math._num import near
    lim = near(lambda x: (x * x - a * a) / (2 * x - 2 * a), float(a))
    v = lim + a
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
