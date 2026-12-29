"""ข้อ 2 — det A = a³ − 7a + 6 = (a − 1)(a − 2)(a + 3).

``solve`` uses the factors for a last column k; ``check`` tries the integers."""
PARAMS = {'k': 2}
ANSWER = 0
VARIANTS = [{'k': 1}]


def solve(k=2):
    return sum({k, 1, -1 - k})                  # different values only


def check(k=2):
    def det(m):
        (a, b, c), (d, e, f), (g, h, i) = m
        return a * e * i + b * f * g + c * d * h - c * e * g - b * d * i - a * f * h
    zeros = [a for a in range(-20, 21) if det(((a, 1, k), (1, a, k), (1, k, a))) == 0]
    assert len(zeros) == 3 or k == 1            # a double root for k = 1
    return sum(zeros)
