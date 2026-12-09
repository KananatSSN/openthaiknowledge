"""ข้อ 9 — y² = −3x²(x + 1) needs x ≤ −1 or x = 0: in [−10, 10] that is −10, …, −1 and 0, eleven integers.

The answer is the count. ``solve`` counts the pieces; ``check`` tests each integer."""

PARAMS = {'k': 3, 'n': 10}
ANSWER = 11
VARIANTS = [{'n': 5}, {'k': 1, 'n': 20}, {'n': 3}]


def solve(k=3, n=10):
    return n + 1


def check(k=3, n=10):
    return sum(1 for x in range(-n, n + 1) if -k * x ** 3 - k * x * x >= 0)
