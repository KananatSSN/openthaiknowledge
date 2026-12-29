"""ข้อ 19 — the best corner is (100, 50).

``check`` tries all whole numbers."""
PARAMS = {'p': (1000, 500)}
ANSWER = 125000
VARIANTS = [{'p': (500, 1000)}, {'p': (800, 600)}]


def solve(p=(1000, 500)):
    return max(p[0] * x + p[1] * y for x, y in ((80, 50), (100, 50), (80, 70)))


def check(p=(1000, 500)):
    return max(p[0] * x + p[1] * y for x in range(80, 151) for y in range(50, 101) if x + y <= 150)
