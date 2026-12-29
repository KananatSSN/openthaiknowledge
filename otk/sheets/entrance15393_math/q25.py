"""ข้อ 25 — P = 78x − 0.04x² − 600; at x = 975 it is 38025 − 600.

``check`` starts from 100 items and adds the change item by item."""
PARAMS = {'p': 6800}
ANSWER = 37425
VARIANTS = [{'p': 7000}]


def solve(p=6800):
    return 78 ** 2 / 0.16 + p - 7800 + 400


def check(p=6800):
    v = best = p
    for x in range(100, 2000):
        v += 78 - 0.08 * (x + 0.5)              # exact for a straight-line rate
        best = max(best, v)
    return best
