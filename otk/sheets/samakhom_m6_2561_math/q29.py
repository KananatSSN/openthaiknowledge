"""ข้อ 29 — sizes of 2 are possible only for |z| = |w| = 1 with z = iw and z = −iw̄, so w = ±i and z = ∓1: 1 − (−i) − 1 = i.

``k`` = −1 is the number before zw. The answer is (real part, imaginary part). ``check`` tries all pairs of whole degrees."""
import cmath
import math

PARAMS = {'k': -1}
ANSWER = (0, 1)
VARIANTS = [{'k': 1}, {'k': 2}, {'k': 0}]


def solve(k):
    return 0, -k


def check(k):
    ring = [cmath.exp(1j * math.radians(d)) for d in range(360)]
    seen = set()
    for z in ring:
        for w in ring:
            if abs(z + 1j * w) > 2 - 1e-9 and abs(z - 1j * w.conjugate()) > 2 - 1e-9:
                v = z * z + k * z * w + w * w
                seen.add((round(v.real, 9) + 0.0, round(v.imag, 9) + 0.0))
    return seen.pop() if len(seen) == 1 else None
