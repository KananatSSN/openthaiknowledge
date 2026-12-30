"""ข้อ 9 — Both roll to the left; B gains 2 m a second.

``check`` rolls both wheels second by second; d is the 1500."""
PARAMS = {'d': 1500}
ANSWER = 750
VARIANTS = [{'d': 900}]


def solve(d=1500):
    return d // (9 - 7)


def check(d=1500):
    a, b, t = 0, d, 0                            # places measured to the right
    while b > a:
        a, b, t = a - 7, b - 9, t + 1
    return t

