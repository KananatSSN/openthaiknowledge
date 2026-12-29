"""ข้อ 50 — x is wanted, so the line is x̂ = (17/30)y − 0.4; y = 120 (hundred thousand) gives 67.6 (ten thousand) baht: 676,000.
(Turning ŷ = 1.7x + 0.9 round gives 705,900.)

``check`` finds the line from the five pairs by the normal equations."""
from fractions import Fraction as F

PARAMS = {'goal': 12000000}
ANSWER = 676000
VARIANTS = [{'goal': 9000000}]


def solve(goal=12000000):
    m = F(5 * 107 - 15 * 30, 5 * 210 - 30 * 30)
    return 10000 * (3 + m * (F(goal, 100000) - 6))


def check(goal=12000000):
    X, Y = (5, 1, 3, 4, 2), (10, 3, 6, 7, 4)
    a, b, c, d = 5, sum(Y), sum(y * y for y in Y), sum(x * y for x, y in zip(X, Y))
    s = sum(X)
    k = a * c - b * b
    p, q = F(s * c - b * d, k), F(a * d - b * s, k)
    return 10000 * (p + q * F(goal, 100000))
