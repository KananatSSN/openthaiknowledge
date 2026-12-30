"""ข้อ 5 — The common points have x = −8, −4 and 2, 3, 4, 5, 6.

``check`` runs through all whole x; e is the end 6 of the common part."""
PARAMS = {'e': 6}
ANSWER = 8
VARIANTS = [{'e': 4}]


def solve(e=6):
    return -8 - 4 + (2 + e) * (e - 1) // 2


def check(e=6):
    p = ((-10, -8), (-5, -8), (-2, 2), (2, 2), (e, e), (e + 2, e - 2), (e + 4, e))
    # the steep part is read as passing through (−4, −4)
    p = p[:2] + ((-4, -4),) + p[2:]
    total = 0
    for x in range(-10, e + 5):
        for (a, c), (b, d) in zip(p, p[1:]):
            if a <= x < b or x == b == e + 4:
                total += x * ((x - c) * (b - a) == (d - c) * (x - a))
    return total

