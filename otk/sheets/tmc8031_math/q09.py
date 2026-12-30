"""ข้อ 9 — For x < 1 the right side is negative and the left positive; for x > 1, x − 1 ≤ x² + x + 1 always holds: (1, ∞).

``check`` compares the options on a net; s is the 1 in x − s."""
from fractions import Fraction

PARAMS = {'s': 1}
ANSWER = '(1, ∞)'
VARIANTS = [{'s': 2}]


def solve(s=1):
    return f'({s}, ∞)'


def check(s=1):
    net = [Fraction(k, 8) for k in range(-160, 161) if k != 8 * s]
    good = [x for x in net if 1 / (x * x + x + 1) <= 1 / (x - s)]
    assert good == [x for x in net if x >= good[0]]
    return f'({good[0] - Fraction(1, 8)}, ∞)'
