"""ข้อ 2.3 — 625³ × 32⁵ = 5¹² × 2²⁵ = 8192 × 10¹², 16 digits; 49^48 ends in 1.

The answer is the units digit. ``check`` computes the numbers."""

PARAMS = {'a': (625, 3), 'b': (32, 5), 'base': 49}
ANSWER = 1
VARIANTS = [{'base': 47}, {'a': (625, 2)}, {'base': 43, 'b': (32, 4)}]


def solve(a=(625, 3), b=(32, 5), base=49):
    m = len(str(a[0] ** a[1] * b[0] ** b[1]))
    return pow(base, 3 * m, 10)


def check(a=(625, 3), b=(32, 5), base=49):
    m = 0
    v = a[0] ** a[1] * b[0] ** b[1]
    while v:
        v //= 10
        m += 1
    d = 1
    for _ in range(3 * m):
        d = d * base % 10
    return d
