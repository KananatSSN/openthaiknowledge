"""ข้อ 35 — ภาพร่างกราฟของ f = (x² + p)/(x² − q²) (p = 1, q = 2).

A sketch has no printed answer; the item records what fixes it: the sign of f on (−∞, −q), (−q, q),
(q, ∞), and the y-intercept −p/q²: ((1, −1, 1), −1/4). ``check`` samples f.
"""

from ._curve import f

PARAMS = {"p": 1.0, "q": 2.0}
ANSWER = ((1, -1, 1), -0.25)
VARIANTS = [{"p": 3.0}, {"q": 1.0}, {"p": 0.5, "q": 3.0}]
TOL = 1e-9
NOTE = "A sketch, with no printed answer; recorded as the sign of f on each interval and the y-intercept."


def solve(p=1.0, q=2.0):
    return ((1, -1, 1), -p / (q * q))


def check(p=1.0, q=2.0):
    signs = tuple(1 if f(p, q, x) > 0 else -1 for x in (-2 * q, 0.3 * q, 2 * q))
    return (signs, f(p, q, 0.0))
