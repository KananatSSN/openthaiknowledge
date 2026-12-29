"""ข้อ 15 — ½|AB × AC| with AB = (2, 2, 4), AC = (2, 4, 6) is ½|(−4, −4, 4)| = 2√3.

``check`` uses Heron's formula."""
import math

PARAMS = {'A': (-2, -4, -4), 'B': (0, -2, 0), 'C': (0, 0, 2)}
ANSWER = 2 * math.sqrt(3)
VARIANTS = [{'C': (1, 0, 2)}, {'A': (0, 0, 0)}, {'A': (1, 2, 3), 'B': (4, 0, -1), 'C': (2, 5, 1)}]


def solve(A=(-2, -4, -4), B=(0, -2, 0), C=(0, 0, 2)):
    a, b, c = (q - p for p, q in zip(A, B))
    d, e, f = (q - p for p, q in zip(A, C))
    return math.hypot(b * f - c * e, c * d - a * f, a * e - b * d) / 2


def check(A=(-2, -4, -4), B=(0, -2, 0), C=(0, 0, 2)):
    x, y, z = math.dist(A, B), math.dist(B, C), math.dist(C, A)
    s = (x + y + z) / 2
    return math.sqrt(s * (s - x) * (s - y) * (s - z))
