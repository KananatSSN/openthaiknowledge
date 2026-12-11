"""ข้อ 2 — P(1) = (a + b + c) + d = 10 and P(0) = d = 6; the odd part flips sign, so P(−1) = −4 + 6 = 2.

The answer is the remainder P(−1). ``check`` builds a concrete P with those remainders and evaluates it."""

PARAMS = {'r1': 10, 'r0': 6}
ANSWER = 2
VARIANTS = [{'r1': 0}, {'r1': -3, 'r0': 4}, {'r1': 7, 'r0': 7}]


def solve(r1=10, r0=6):
    return 2 * r0 - r1


def check(r1=10, r0=6):
    a, b = 3, -5
    c = r1 - r0 - a - b
    P = lambda x: a * x ** 5 + b * x ** 3 + c * x + r0
    assert P(1) == r1 and P(0) == r0
    return P(-1)
