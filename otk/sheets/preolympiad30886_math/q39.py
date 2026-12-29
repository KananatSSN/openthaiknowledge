"""ข้อ 39 — The product is ≤ 0 for x ≤ −5 or x ≥ 7, so 2 is the option that fails.

(x + p)(q − x) ≤ 0; the answer lists the options that fail. ``check`` substitutes."""

PARAMS = {'p': 5, 'q': 7}
ANSWER = (2,)
VARIANTS = [{'p': 6}, {'q': 8}, {'p': 7, 'q': 1}]
OPTIONS = (-6, -5, 2, 7)


def solve(p=5, q=7):
    return tuple(x for x in OPTIONS if -p < x < q)


def check(p=5, q=7):
    return tuple(x for x in OPTIONS if (x + p) * (q - x) > 0)
