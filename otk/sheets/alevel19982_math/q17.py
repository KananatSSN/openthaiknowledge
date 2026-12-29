"""ข้อ 17 — The equal distances give a² = −b − 1; with the ellipse 2b² − 3b − 9 = 0, and only b = −3/2 leaves a² ≥ 0.

The ellipse is x²/p + y²/q = 1. ``check`` walks along the ellipse."""
import math

PARAMS = {'p': 2, 'q': 3, 'focus': 1.25, 'line': 0.75}
ANSWER = -1.5
VARIANTS = [{'p': 4}, {'q': 5}, {'p': 3, 'q': 4, 'focus': 1.5, 'line': 1}]


def solve(p=2, q=3, focus=1.25, line=0.75):
    m, c = 2 * (line - focus), line ** 2 - focus ** 2          # a² = m·b + c
    d = math.sqrt(m * m - 4 * (p / q) * (c - p))               # (p/q)b² + m·b + c − p = 0
    b, = [b for b in ((-m + d) * q / (2 * p), (-m - d) * q / (2 * p)) if m * b + c >= 0]
    return b


def check(p=2, q=3, focus=1.25, line=0.75):
    def gap(t):
        x, y = math.sqrt(p) * math.cos(t), math.sqrt(q) * math.sin(t)
        return math.hypot(x, y + focus) - abs(y + line)
    lo, hi = -math.pi / 2, math.pi / 2                          # negative at the bottom, positive on top
    assert gap(lo) < 0 < gap(hi)
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if gap(mid) < 0 else (lo, mid)
    return math.sqrt(q) * math.sin(lo)
