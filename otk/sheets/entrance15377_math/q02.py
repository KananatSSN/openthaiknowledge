"""ข้อ 2 — a² − a − 17 = 3 gives a = 5; the remainder of x² + ax at x = −a² is a⁴ − a³.

``check`` tries whole a and divides out."""
PARAMS = {'k': 17, 'r': 3}
ANSWER = 500
VARIANTS = [{'r': -5}, {'k': 9}]


def solve(k=17, r=3):
    a = (1 + (1 + 4 * (k + r)) ** 0.5) / 2
    return a ** 4 - a ** 3


def check(k=17, r=3):
    a = next(a for a in range(1, 100) if a * a - a - k == r)
    # x² + ax = (x + a²)(x + a − a²) + remainder
    return 0 - a * a * (a - a * a)
