"""ข้อ 12 — a = −1 and b = 2, so f(−1) = 3 and f″(3) = −18 + 2.

``check`` tries whole a and b and takes second differences, exact for a cubic."""
PARAMS = {'f1': 3, 'at': -1}
ANSWER = -16
VARIANTS = [{'f1': 1}, {'at': 0}]


def solve(f1=3, at=-1):
    b = f1 - 1
    return -6 * (-at ** 3 + at ** 2 + at + b) + 2


def check(f1=3, at=-1):
    a, b = next((a, b) for a in range(-9, 10) for b in range(-9, 10) if 3 * a + 2 + 1 == 0 and a + 2 + b == f1)

    def f(x):
        return ((a * x + 1) * x + 1) * x + b
    x = f(at)
    return f(x + 1) - 2 * f(x) + f(x - 1)
