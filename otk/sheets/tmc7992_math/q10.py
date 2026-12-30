"""ข้อ 10 — 2 + 2p + 3 = 0 gives p = −5/2.

``check`` searches for a right angle by Pythagoras; k is the third part of b."""
PARAMS = {'k': 3}
ANSWER = -5 / 2
VARIANTS = [{'k': 4}]


def solve(k=3):
    return -(2 + k) / 2


def check(k=3):
    found = []
    for j in range(-80, 81):
        p = j / 8
        if 1 + (p - 2) ** 2 + (1 - k) ** 2 == 5 + p * p + 5 + k * k:
            found.append(p)
    assert len(found) == 1
    return found[0]
