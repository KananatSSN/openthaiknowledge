"""ข้อ 3 — √2 = 1.414… is irrational and 1/3 = 0.333… is rational, so both statements are right.

``repeating`` limits the decimals to repeating ones. The answer lists the right statements.
``check`` finds one example of each kind by division and by a square that is never whole."""
import math

PARAMS = {'repeating': False}
ANSWER = 'ก, ข'
VARIANTS = [{'repeating': True}]


def solve(repeating=False):
    return 'ข' if repeating else 'ก, ข'


def check(repeating=False):
    true = []
    no_period = not repeating and all(math.isqrt(2 * q * q) ** 2 != 2 * q * q for q in range(1, 2000))
    if no_period:
        true.append('ก')
    left, seen = 1, []
    while left and left not in seen:      # long division of 1 by 3
        seen.append(left)
        left = left * 10 % 3
    if left:
        true.append('ข')
    return ', '.join(true)
