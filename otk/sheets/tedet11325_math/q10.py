"""ข้อ 10 — −1 + 1 + 1.

``check`` multiplies step by step; n is the power 300."""
PARAMS = {'n': 300}
ANSWER = 1
VARIANTS = [{'n': 301}]


def solve(n=300):
    sign = lambda k: 1 - 2 * (k % 2)
    return sign(105) + sign(n) - sign(305)


def check(n=300):
    def power(k):
        v = 1
        for _ in range(k):
            v = -v
        return v
    return power(105) + power(n) - power(305)

