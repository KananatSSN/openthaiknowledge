"""ข้อ 24 — a ○ b = (a + 1)(b + 1): 3(a + 1) = 2025 gives a = 674, b + 1 = 2 gives b = 1, and a ○ b = 675 × 2 = 1350.

The answer is a ○ b. ``check`` searches a and b with the rule as printed."""

PARAMS = {'v1': 2025, 'v2': 2}
ANSWER = 1350
VARIANTS = [{'v1': 3000}, {'v2': 5}, {'v1': 63, 'v2': 4}]


def solve(v1=2025, v2=2):
    a = v1 // 3 - 1
    b = v2 - 1
    return (a + 1) * (b + 1)


def check(v1=2025, v2=2):
    op = lambda a, b: a * b + a + b + 1
    a = next(a for a in range(-10, 10000) if op(a, 2) == v1)
    b = next(b for b in range(-10, 10000) if op(0, b) == v2)
    return op(a, b)
