"""ข้อ 4 — 20m + 100 = 0 gives m = −5.

``check`` searches for a right angle by Pythagoras; k is the second part of u."""
PARAMS = {'k': 5}
ANSWER = -5
VARIANTS = [{'k': 8}]


def solve(k=5):
    return -k


def check(k=5):
    found = [m for m in range(-50, 51) if (m - 20) ** 2 + (k - 20) ** 2 == m * m + k * k + 800]
    assert len(found) == 1
    return found[0]
