"""ข้อ 2 — √a − √b = (2√2 + 3√3)/(√2 + √3) = (2√2 + 3√3)(√3 − √2) = 5 − √6, so a = 25, b = 6 and 2a − 3b = 32: units digit 2.

The answer is the units digit. ``p, q`` are the multiples in √8 = 2√2 and √27 = 3√3. ``solve`` rationalises; ``check`` searches a and
b numerically."""

PARAMS = {'p': 2, 'q': 3}
ANSWER = 2
VARIANTS = [{'p': 1, 'q': 2}, {'p': 1, 'q': 3}, {'p': 2, 'q': 5}]


def solve(p=2, q=3):
    a = (3 * q - 2 * p) ** 2
    b = 6 * (q - p) ** 2
    return (2 * a - 3 * b) % 10


def check(p=2, q=3):
    import math
    rhs = (p * math.sqrt(2) + q * math.sqrt(3)) / (math.sqrt(2) + math.sqrt(3))
    for a in range(1, 600):
        for b in range(1, 600):
            if abs(math.sqrt(a) - math.sqrt(b) - rhs) < 1e-9:
                return (2 * a - 3 * b) % 10
    return None
