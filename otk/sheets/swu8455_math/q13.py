"""ข้อ 13 — a rectangle 42 wide with one 42 m divider: 2L + 3 × 42 = 354 gives L = 114, an area of 4788 m².

The answer is the area. ``check`` tries lengths."""

from fractions import Fraction

PARAMS = {'fence': 354, 'w': 42, 'dividers': 1}
ANSWER = 4788
VARIANTS = [{'fence': 400}, {'w': 40}, {'dividers': 2, 'fence': 396}]
NOTE = 'The fence is read as the rectangle plus one divider across its width.'


def solve(fence=354, w=42, dividers=1):
    L = Fraction(fence - (2 + dividers) * w, 2)
    v = L * w
    return int(v) if v.denominator == 1 else float(v)


def check(fence=354, w=42, dividers=1):
    return next((L * w for L in range(1, fence) if 2 * L + (2 + dividers) * w == fence), None)
