"""ข้อ 9 — (a + b)²/(a² + b²) = 1 + 2ab/(a² + b²); a and b are the same multiple of cos 32.5° and sin 32.5°, so it is
1 + sin 65° = 1 + cos 25°.

The angles are p and q in degrees. ``check`` evaluates the quotient as printed."""
import math

PARAMS = {'p': 15, 'q': 50}
ANSWER = 1 + math.cos(math.radians(25))
VARIANTS = [{'p': 20}, {'q': 100}, {'p': 5, 'q': 7}]


def solve(p, q):
    return 1 + math.sin(math.radians(p + q))


def check(p, q):
    a = math.cos(math.radians(p)) + math.cos(math.radians(q))
    b = math.sin(math.radians(p)) + math.sin(math.radians(q))
    return (a + b) ** 2 / (a * a + b * b)
