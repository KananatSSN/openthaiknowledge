"""ข้อ 15 — (100 − x)(100 + 2x) is largest halfway between −50 and 100.

``check`` scans the tenths; k is the 2 of 2x."""
PARAMS = {'k': 2}
ANSWER = 25
VARIANTS = [{'k': 4}]


def solve(k=2):
    return (100 - 100 / k) / 2


def check(k=2):
    return max(range(0, 1000), key=lambda x: (1000 - x) * (1000 + k * x)) / 10

