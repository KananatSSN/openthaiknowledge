"""ข้อ 2 — (a³ + b)/(a − b) + (b³ + a)/(b − a) = (a³ − b³ − (a − b))/(a − b) = a² + ab + b² − 1 = (a + b)² − ab − 1 = 400 + 26 − 1 = 425.

The answer is the value for x² − sx + p = 0 (s = 20, p = −26). ``check`` takes the roots and evaluates the fractions."""

PARAMS = {'s': 20, 'p': -26}
ANSWER = 425
VARIANTS = [{'s': 7}, {'p': -5}, {'s': 3, 'p': -40}]
TOL = 1e-9


def solve(s=20, p=-26):
    return s * s - p - 1


def check(s=20, p=-26):
    import math
    d = math.sqrt(s * s - 4 * p)
    a, b = (s + d) / 2, (s - d) / 2
    v = (a ** 3 + b) / (a - b) + (b ** 3 + a) / (b - a)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
