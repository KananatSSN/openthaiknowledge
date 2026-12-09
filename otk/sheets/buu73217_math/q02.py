"""ข้อ 2 — lim_{x→p} (a x² + b x + c)/(x² − p²) with the numerator vanishing at p (a = −2, b = 9, p = 4, c = −ap² − bp = −4):
cancel (x − p): the limit is N′(p)/(2p) = (2ap + b)/(2p) = −7/8.

The answer is −7/8. ``check`` evaluates around x = p (``_num.near``).
"""

from ._num import near

PARAMS = {"a": -2.0, "b": 9.0, "p": 4.0}
ANSWER = -7 / 8
VARIANTS = [{"a": 1.0}, {"b": 0.0}, {"p": 2.0, "a": 3.0}]
TOL = 1e-8


def solve(a=-2.0, b=9.0, p=4.0):
    return (2 * a * p + b) / (2 * p)


def check(a=-2.0, b=9.0, p=4.0):
    c = -a * p * p - b * p
    return near(lambda x: (a * x * x + b * x + c) / (x * x - p * p), p)
