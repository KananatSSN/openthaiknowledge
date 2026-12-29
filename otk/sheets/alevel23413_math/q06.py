"""ข้อ 6 — With t = a^(1/3) the expression is t² + 2tb + b² = (∛a + b)².

``root`` is the 3 of the exponents. The answer names the fitting option. ``check`` compares values."""
import math

PARAMS = {'root': 3}
ANSWER = '(∛a + b)²'
VARIANTS = [{'root': 2}, {'root': 4}]
SIGN = {2: '√', 3: '∛', 4: '∜'}


def solve(root=3):
    return f'({SIGN[root]}a + b)²'


def check(root=3):
    pairs = [(2.0, 0.3), (5.0, 1.7), (0.4, 3.1)]
    fits = []
    for n, sign in SIGN.items():
        for plus in (1, -1):
            for power, up in ((2, '²'), (3, '³')):
                if all(math.isclose((a ** (1 / n) + plus * b) ** power,
                                    a ** (2 / root) + 2 * a ** (1 / root) * b + b * b) for a, b in pairs):
                    fits.append(f"({sign}a {'+' if plus > 0 else '−'} b){up}")
    return ', '.join(fits)
