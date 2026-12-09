"""ข้อ 10 — 5² + 12² = 13², so CA is a diameter and the circumference is 13π.

The answer is the circumference. ``solve`` uses the sine rule on the largest angle; ``check`` R = abc/4K with Heron's formula."""

PARAMS = {'sides': (5, 12, 13)}
ANSWER = 13 * 3.141592653589793
VARIANTS = [{'sides': (7, 24, 25)}, {'sides': (6, 8, 10)}, {'sides': (13, 14, 15)}]
TOL = 1e-9


def solve(sides=(5, 12, 13)):
    import math
    a, b, c = sorted(sides)
    C = math.acos((a * a + b * b - c * c) / (2 * a * b))
    return 2 * math.pi * c / (2 * math.sin(C))


def check(sides=(5, 12, 13)):
    import math
    a, b, c = sides
    s = (a + b + c) / 2
    K = math.sqrt(s * (s - a) * (s - b) * (s - c))
    return 2 * math.pi * a * b * c / (4 * K)
