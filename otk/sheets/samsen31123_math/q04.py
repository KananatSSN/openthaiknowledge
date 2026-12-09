"""ข้อ 4 — A = ห.ร.ม.(72, 120) = 24; B is the least three-digit number ≡ 3 (mod 60): 123. B − A = 99.

The answer is B − A. ``check`` tries every candidate."""

PARAMS = {'x': 79, 'y': 127, 'r': 7, 'divs': (5, 12, 15), 's': 3}
ANSWER = 99
VARIANTS = [{'y': 151}, {'s': 4}, {'divs': (4, 6, 10), 's': 1}]


def solve(x=79, y=127, r=7, divs=(5, 12, 15), s=3):
    import math
    A = math.gcd(x - r, y - r)
    L = math.lcm(*divs)
    B = (100 - s + L - 1) // L * L + s
    return B - A


def check(x=79, y=127, r=7, divs=(5, 12, 15), s=3):
    A = max(a for a in range(r + 1, max(x, y)) if x % a == r and y % a == r)
    B = next(b for b in range(100, 1000) if all(b % d == s for d in divs))
    return B - A
