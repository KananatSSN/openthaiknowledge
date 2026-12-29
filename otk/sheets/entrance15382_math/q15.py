"""ข้อ 15 — x² ≤ x + 2 gives −1 ≤ x ≤ 2; y runs from 0 to 4.

``check`` tests a fine grid of points."""
PARAMS = {'k': 2}
ANSWER = '[-1, 2], [0, 4]'
VARIANTS = [{'k': 6}, {'k': 12}]


def solve(k=2):
    r = (1 + 4 * k) ** 0.5
    lo, hi = (1 - r) / 2, (1 + r) / 2
    return f'[{lo:g}, {hi:g}], [0, {hi + k:g}]'


def check(k=2):
    pts = [(i / 4, j / 4) for i in range(-40, 41) for j in range(-40, 81) if i * i / 16 <= j / 4 <= i / 4 + k]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return f'[{min(xs):g}, {max(xs):g}], [{min(ys):g}, {max(ys):g}]'
