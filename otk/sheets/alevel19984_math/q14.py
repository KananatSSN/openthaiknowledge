"""ข้อ 14 — The distances from R add to 20; at (0, a) they are a and √(a² + 100), so a = 7.5 and a − b = 15.

``check`` uses the equation of the ellipse."""
import math

PARAMS = {'q': 10, 'r': 15}
ANSWER = 15
VARIANTS = [{'r': 12}, {'q': 8}, {'q': 6, 'r': 9}]


def solve(q=10, r=15):
    total = r + (r - q)
    return 2 * (total ** 2 - q ** 2) / (2 * total)


def check(q=10, r=15):
    a, c = r - q / 2, q / 2                      # centre (q/2, 0)
    b2 = a * a - c * c
    return 2 * math.sqrt(b2 * (1 - (q / 2) ** 2 / a ** 2))
