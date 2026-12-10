"""ข้อ 15 — the centre lies on the normal to 3x − 4y = 0 at (4, 3) and is r from the y-axis: (r − 4)·5/3 = −r
gives r = 5/2 with centre (5/2, 5), above the x-axis (the other circle, r = 10, has its centre at (10, −5)).

The answer is the radius. ``solve`` walks along the normal; ``check`` solves for the centre (r, k) directly."""

from fractions import Fraction

PARAMS = {'p': 4, 'q': 3}
ANSWER = Fraction(5, 2)
VARIANTS = [{'p': 12, 'q': 5}, {'p': 3, 'q': 4}, {'p': 8, 'q': 6}]


def solve(p=4, q=3):
    # Line qx − py = 0 through (p, q); unit-free normal (q, −p), length L = √(p² + q²).
    L = Fraction(int((p * p + q * q) ** 0.5))
    assert L * L == p * p + q * q
    radii = []
    for s in (Fraction(1), Fraction(-1)):           # centre (p, q) + t·s·(q, −p)/L, radius t
        # tangent to the y-axis: |p + t s q / L| = t
        for sign in (1, -1):
            den = sign - s * q / L
            if den:
                t = p / den
                cx, cy = p + t * s * q / L, q - t * s * p / L
                if t > 0 and cx > 0 and cy > 0:
                    radii.append(t)
    return radii[0] if len(set(radii)) == 1 else None


def check(p=4, q=3):
    # centre (r, k): (r − p, k − q) is parallel to (q, −p), and its length is r
    found = set()
    for den in range(1, 31):
        for num in range(1, 60 * den):
            r = Fraction(num, den)
            k = q - Fraction(p, q) * (r - p)
            if (r - p) ** 2 + (k - q) ** 2 == r * r and k > 0:
                found.add(r)
    return found.pop() if len(found) == 1 else None
