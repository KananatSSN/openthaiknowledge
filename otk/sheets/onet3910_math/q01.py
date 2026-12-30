"""ข้อ 1 — 65000/500 = 130.

``check`` counts the chairs of each shop; k is the money of the second shop."""
PARAMS = {'k': 55000}
ANSWER = 130
VARIANTS = [{'k': 45000}]


def solve(k=55000):
    return (120000 - k) // 500


def check(k=55000):
    return 120000 // 500 - k // 500

