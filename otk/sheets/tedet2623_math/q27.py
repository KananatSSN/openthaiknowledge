"""ข้อ 27 — 6,000 cm in 150 steps.

``check`` tries the step lengths; n is the 150."""
PARAMS = {'n': 150}
ANSWER = 40
VARIANTS = [{'n': 120}]


def solve(n=150):
    return 60 * 100 // n


def check(n=150):
    return next(s for s in range(1, 200) if s * n == 60 * 100)

