"""ข้อ 35 — dividing by 1 + i, |z + 1| = |z + 3 − 2i| since (5 + i)/(1 + i) = 3 − 2i. So 2x + 1 = 6x − 4y + 13, x − y = −3, and x² + y² = 65: (4, 7),
sum 11.

``w`` is the 5 + i and ``n`` the 65. ``check`` walks along the circle in the first quadrant."""
import math

PARAMS = {'w': 5 + 1j, 'n': 65}
ANSWER = 11
TOL = 1e-6
VARIANTS = [{'n': 89}, {'n': 29}, {'w': 5 + 3j, 'n': 100}]


def solve(w, n):
    q = w / (1 + 1j)
    # |z + 1|² = |z + q|²: 2(Re q − 1)x + 2 Im q·y = 1 − |q|²
    a, b, c = 2 * (q.real - 1), 2 * q.imag, 1 - abs(q) ** 2
    d = a * a + b * b
    off = math.sqrt(n * d - c * c)
    points = [((a * c + e * b * off) / d, (b * c - e * a * off) / d) for e in (1, -1)]
    (x, y), = [(x, y) for x, y in points if x > 0 and y > 0]
    return x + y


def check(w, n):
    r = math.sqrt(n)
    z = lambda t: complex(r * math.cos(t), r * math.sin(t))
    g = lambda t: abs((z(t) + 1) * (1 + 1j) / (z(t) * (1 + 1j) + w)) - 1
    lo, hi = 1e-9, math.pi / 2 - 1e-9
    assert g(lo) * g(hi) < 0
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if g(t) * g(lo) > 0 else (lo, t)
    return z(lo).real + z(lo).imag
