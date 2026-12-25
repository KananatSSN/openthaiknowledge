"""ข้อ 10 — b = −2a and a + c = √2·cos 45° = 1 give 6a² − 2a = 0: w = (1/3, −2/3, 2/3) and ab + c² = 2/9.

``angle`` is the 45°. The answer lists the values for all w with a ≠ 0. ``check`` turns a unit vector in the plane perpendicular to u."""
import math
from fractions import Fraction

PARAMS = {'angle': 45}
ANSWER = (Fraction(2, 9),)
VARIANTS = [{'angle': 60}, {'angle': 90}, {'angle': 50}]


def tidy(values):
    out = []
    for v in sorted(values):
        if not out or v - out[-1] > 1e-6:
            out.append(v)
    return tuple(out)


def solve(angle):
    s = math.sqrt(2) * math.cos(math.radians(angle))
    d = math.sqrt(4 * s * s - 24 * (s * s - 1))
    return tidy(-2 * a * a + (s - a) ** 2 for a in ((2 * s - d) / 12, (2 * s + d) / 12) if abs(a) > 1e-9)


def check(angle):
    w = lambda t: (math.cos(t) / math.sqrt(5), -2 * math.cos(t) / math.sqrt(5), math.sin(t))
    g = lambda t: (w(t)[0] + w(t)[2]) / math.sqrt(2) - math.cos(math.radians(angle))
    ts = [0.0007 + 2 * math.pi * k / 2000 for k in range(2001)]
    out = []
    for p, q in zip(ts, ts[1:]):
        if g(p) * g(q) < 0:
            for _ in range(80):
                m = (p + q) / 2
                p, q = (m, q) if g(m) * g(p) > 0 else (p, m)
            a, b, c = w(p)
            if abs(a) > 1e-9:
                out.append(a * b + c * c)
    return tidy(out)
