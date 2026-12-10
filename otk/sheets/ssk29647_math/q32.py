"""ข้อ 1.32 — a is the sum of a factor pair of 24: 25, 14, 11, 10; together 60.

The answer is the sum of possible a. ``check`` tries integer roots."""

PARAMS = {'c': 24}
ANSWER = 60
VARIANTS = [{'c': 36}, {'c': 12}, {'c': 30}]


def solve(c=24):
    return sum(d + c // d for d in range(1, c + 1) if c % d == 0 and d <= c // d)


def check(c=24):
    s = set()
    for a in range(1, c + 2):
        for r in range(1, c + 1):
            if r * r - a * r + c == 0 or r * r + a * r + c == 0:
                s.add(a)
    return sum(s)
