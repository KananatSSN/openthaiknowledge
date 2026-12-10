"""ข้อ 39 — thousands digit 1: the other three add to 3 (10 ways); 2: they add to 6 with hundreds digit 0, 1, 2 (7 + 6 + 5): 28.

The answer is the count. ``check`` tests every number below the limit."""

PARAMS = {'limit': 2300}
ANSWER = 28
VARIANTS = [{'limit': 2000}, {'limit': 3000}, {'limit': 5000}]


def solve(limit=2300):
    total = 0
    for a in range(1, 10):
        for h in range(10):
            for t in range(10):
                u = 3 * a - h - t
                if 0 <= u <= 9 and a * 1000 + h * 100 + t * 10 + u < limit:
                    total += 1
    return total


def check(limit=2300):
    return sum(1 for n in range(1000, limit) if 3 * (n // 1000) == sum(int(c) for c in str(n)[1:]))
