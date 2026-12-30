"""ข้อ 3 — 322 + 32.

``check`` counts the signs of each kind; k is the number of arches in the second number."""
PARAMS = {'k': 3}
ANSWER = 354
VARIANTS = [{'k': 5}]


def solve(k=3):
    return 322 + 10 * k + 2


def check(k=3):
    signs = ['coil'] * 3 + ['arch'] * (2 + k) + ['line'] * 4
    return sum({'coil': 100, 'arch': 10, 'line': 1}[s] for s in signs)

