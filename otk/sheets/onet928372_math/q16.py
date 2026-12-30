"""ข้อ 16 — x boys and x − 13 girls: x + (x − 13) = 57. The answer is the option number.

``check`` finds the numbers and puts them into the equations; d is the 13."""
PARAMS = {'d': 13}
ANSWER = 1
VARIANTS = [{'d': -13}]


def solve(d=13):
    return 1 if d > 0 else 2


def check(d=13):
    x = next(b for b in range(58) if b - (57 - b) == d)
    e = abs(d)
    return next(k for k, v in enumerate((x + x - e, x + x + e, x + e, x - e), 1) if v == 57)

