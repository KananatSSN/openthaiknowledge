"""ข้อ 28 — z = 1.2, so 70 + 18.

``check`` tries whole marks."""
PARAMS = {'maths': 72}
ANSWER = 88
VARIANTS = [{'maths': 64}, {'maths': 52}]


def solve(maths=72):
    return 70 + 1.5 * (maths - 60)


def check(maths=72):
    return next(e for e in range(0, 151) if (e - 70) * 10 == (maths - 60) * 15)
