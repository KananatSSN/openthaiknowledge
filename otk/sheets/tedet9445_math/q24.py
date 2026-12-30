"""ข้อ 24 — 4 + 30 − 9 = 25.

``check`` presses the keys one after the other; k is the 30."""
from math import isqrt, sqrt

PARAMS = {'k': 30}
ANSWER = 5
VARIANTS = [{'k': 21}]


def solve(k=30):
    return isqrt(4 + k - 9)


def check(k=30):
    memory = screen = 0
    for key in ('MC', 16, 'root', 'M+', k, 'M+', 81, 'root', 'M-', 'MR', 'root'):
        if key == 'MC':
            memory = 0
        elif key == 'MR':
            screen = memory
        elif key == 'M+':
            memory += screen
        elif key == 'M-':
            memory -= screen
        elif key == 'root':
            screen = sqrt(screen)
        else:
            screen = key
    return screen

