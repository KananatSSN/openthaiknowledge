"""ข้อ 20 — √(30 − 2m) is whole when 30 − 2m is 0, 4 or 16: m = 15, 13, 7, three values.

The answer is the count. ``solve`` runs over the even squares; ``check`` tests every m."""

PARAMS = {'a': 30, 'b': 2}
ANSWER = 3
VARIANTS = [{'a': 50}, {'a': 36, 'b': 4}, {'a': 20}]
NOTE = "The stem has no 'how many'; read as a count."


def solve(a=30, b=2):
    return sum(1 for k in range(0, a + 1) if k * k < a and (a - k * k) % b == 0)


def check(a=30, b=2):
    import math
    return sum(1 for m in range(1, a // b + 1) if math.isqrt(a - b * m) ** 2 == a - b * m)
