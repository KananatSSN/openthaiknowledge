"""ข้อ 36 — (x − 2)(x + 3) ≤ 0 means −3 ≤ x ≤ 2, so 3 is the option that fails.

(x − p)(x + q) ≤ 0; the answer lists the options outside [−q, p]. ``check`` looks at signs."""

PARAMS = {'p': 2, 'q': 3}
ANSWER = (3,)
VARIANTS = [{'p': 1}, {'q': 2}, {'p': 5, 'q': 1}]
OPTIONS = (-3, -2, 2, 3)


def solve(p=2, q=3):
    return tuple(x for x in OPTIONS if not -q <= x <= p)


def check(p=2, q=3):
    return tuple(x for x in OPTIONS if (x > p and x > -q) or (x < p and x < -q))
