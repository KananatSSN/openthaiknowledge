"""ข้อ 3.1 — f = 3x − 1 (x < 2), 5 (x = 2), x² − 1 (x > 2): at 2 the left limit is 5 and the right 3, so the limit does not exist; at 0 it
is −1.

The answer is (limit at 2, limit at 0), "DNE" where the sides differ. ``check`` evaluates close to each point."""

PARAMS = {'m': 3.0, 'c': -1.0, 'k': -1.0}
ANSWER = ("DNE", -1.0)
VARIANTS = [{'m': 2.0}, {'c': 1.0}, {'m': 1.5, 'c': 0.0, 'k': 3.0}]
TOL = 1e-6
NOTE = 'The piece 3x − 1 is printed for x ≤ 2 with f(2) = 5 as well; the limits do not depend on f(2).'


def solve(m=3.0, c=-1.0, k=-1.0):
    left, right = 2 * m + c, 4 + k
    return ("DNE" if abs(left - right) > 1e-12 else left, c)


def check(m=3.0, c=-1.0, k=-1.0):
    f = lambda x: m * x + c if x < 2 else (5.0 if x == 2 else x * x + k)
    h = 1e-7
    lf, r = f(2 - h), f(2 + h)
    at2 = "DNE" if abs(lf - r) > 1e-4 else round(lf, 5)
    return (at2, round((f(-h) + f(h)) / 2, 6))
