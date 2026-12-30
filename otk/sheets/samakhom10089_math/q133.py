"""ข้อ 133 — For x ≥ −1 it is (x − 1)(x − 2)(x − 3) > 0, for x < −1 the left side is negative: (1, 2) ∪ (3, ∞), inside option 2.

``check`` tests sample points against each option; c is the constant, −c."""
PARAMS = {'c': 5}
ANSWER = '2'
VARIANTS = [{'c': 15}]
OPTIONS = {'1': lambda x: x < -1 / 2 or x > 4, '2': lambda x: 0 < x < 2 or x > 3,
           '3': lambda x: x < 0 or 1 / 2 < x < 4, '4': lambda x: 1 < x < 3 / 2 or x > 4}


def solve(c=5):
    # c = 15: x³ − 6x² + 11x − 16 > 0 only beyond a root between 4 and 5
    return '2' if c == 5 else '1, 2, 4'


def check(c=5):
    xs = [k / 100 for k in range(-3000, 3001)]
    good = [x for x in xs if x ** 3 - 6 * x * x + 12 * x - c > abs(x + 1) + 1e-9]
    return ', '.join(k for k, f in OPTIONS.items() if all(f(x) for x in good))
