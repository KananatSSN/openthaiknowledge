"""ข้อ 38 — 5x < 12 means x < 2.4, so 3 is the option that fails.

2x − p < −3x + q; the answer lists the options that fail. ``check`` substitutes."""

PARAMS = {'p': 5, 'q': 7}
ANSWER = (3,)
VARIANTS = [{'q': 4}, {'p': 9}, {'p': 1, 'q': -12}]
OPTIONS = (-2, -5, 2, 3)


def solve(p=5, q=7):
    return tuple(x for x in OPTIONS if x >= (p + q) / 5)


def check(p=5, q=7):
    return tuple(x for x in OPTIONS if not 2 * x - p < -3 * x + q)
