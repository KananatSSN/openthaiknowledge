"""ข้อ 11 — x³ + px² + qx + c − 10 is divisible by x² + ax + b, so the third factor is its only real root r: a = p + r, b = −(c − 10)/r.

``check`` divides by every x² + ax + b with small whole a and b."""
PARAMS = {'p': -3, 'q': 5, 'c': 7, 'rem': 10}
ANSWER = 1
VARIANTS = [{'q': 6, 'c': 2}, {'p': 0, 'q': 1, 'c': 0, 'rem': 10}]


def solve(p=-3, q=5, c=7, rem=10):
    k = c - rem
    lo, hi = -50.0, 50.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid ** 3 + p * mid ** 2 + q * mid + k < 0 else (lo, mid)
    return p + lo - k / lo


def check(p=-3, q=5, c=7, rem=10):
    found = {a + b for a in range(-30, 31) for b in range(-30, 31)
             if q - b - a * (p - a) == 0 and c - b * (p - a) == rem}
    assert len(found) == 1
    return found.pop()
