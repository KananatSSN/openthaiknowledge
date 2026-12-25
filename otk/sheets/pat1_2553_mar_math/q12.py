"""ข้อ 12 — for x > 0, t = (½)ˣ lies in (0, 1) and a = −(t² + 2t), which runs through (−3, 0): choice 2.

(½)^(x − 1) is ``b`` = 2 times (½)ˣ. The answer is the two ends. ``check`` takes the values at the ends of x > 0."""
PARAMS = {'b': 2}
ANSWER = (-3, 0)
TOL = 1e-6
VARIANTS = [{'b': 4}, {'b': 1}, {'b': 8}]


def solve(b):
    return -(1 + b), 0


def check(b):
    a = lambda x: -(0.25 ** x + b * 0.5 ** x)
    xs = [1e-9 * 1.5 ** k for k in range(62)]             # up to about 60
    values = [a(x) for x in xs]
    assert values == sorted(values)
    return values[0], values[-1]
