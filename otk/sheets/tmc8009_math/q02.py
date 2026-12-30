"""ข้อ 2 — The value is (x + 2y)² + 4(x + 2y) + 10 = 100 + 40 + 10 = 150.

``check`` puts numbers in; s is the 10 of x + 2y."""
PARAMS = {'s': 10}
ANSWER = 150
VARIANTS = [{'s': 8}]


def solve(s=10):
    return s * s + 4 * s + 10


def check(s=10):
    values = set()
    for y in range(-5, 6):
        x = s - 2 * y
        values.add(x * x + 4 * y * y + 4 * x + 8 * y + 4 * x * y + 10)
    return values.pop() if len(values) == 1 else None

