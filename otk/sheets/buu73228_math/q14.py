"""ข้อ 6.2 — f = x/(1 − x²) crosses both axes only at the origin: (0, 0).

A sketch; recorded as (y-intercept, x-intercept) for (x − b)/(1 − x²). ``check`` evaluates and bisects."""

PARAMS = {'b': 0.0}
ANSWER = (0.0, 0.0)
VARIANTS = [{'b': 0.5}, {'b': -0.5}, {'b': 3.0}]
TOL = 1e-9
NOTE = 'A sketch, with no printed answer; recorded as the key features that fix it.'


def solve(b=0.0):
    return (-b, b)


def check(b=0.0):
    f = lambda x: (x - b) / (1 - x * x)
    lo, hi = b - 0.25, b + 0.25
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(lo) * f(m) > 0 else (lo, m)
    return (f(0.0) + 0.0, round(lo, 9) + 0.0)
