"""ข้อ 7 — (x + 3)(x − 2) = 0, so x = −3 or 2.

x(x + p) = q(x + p). ``check`` scans the integers."""

PARAMS = {'p': 3, 'q': 2}
ANSWER = (-3, 2)
VARIANTS = [{'p': 5}, {'q': -7}, {'p': -4, 'q': 9}]


def solve(p=3, q=2):
    return tuple(sorted((-p, q)))


def check(p=3, q=2):
    return tuple(x for x in range(-50, 51) if x * x + p * x == q * x + q * p)
