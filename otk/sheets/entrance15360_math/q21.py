"""ข้อ 21 — f′(x) = 3(x² − 2x + 2) gives a = −3, b = 6; f(3) = 18 + c = 10 gives c = −8 and f(1) = −4.

The root is p + qi. ``check`` integrates f′ from 3 back to 1."""
PARAMS = {'p': 1, 'q': 1, 'r': 10}
ANSWER = -4
VARIANTS = [{'r': 14}, {'p': 2, 'q': 3}]


def solve(p=1, q=1, r=10):
    a, b = -3 * p, 3 * (p * p + q * q)
    c = r - 27 - 9 * a - 3 * b
    return 1 + a + b + c


def check(p=1, q=1, r=10):
    def slope(x):
        return (3 * (x - complex(p, q)) * (x - complex(p, -q))).real
    return r - 2 / 6 * (slope(1) + 4 * slope(2) + slope(3))     # Simpson's rule is exact here
