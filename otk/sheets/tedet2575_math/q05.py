"""ข้อ 5 — 50 g salt; the water goes from 250 g to 150 g.

``check`` takes water away gram by gram; k is the 3 of 3 : 1."""
PARAMS = {'k': 3}
ANSWER = 100
VARIANTS = [{'k': 4}]


def solve(k=3):
    return (5 - k) * 300 // 6


def check(k=3):
    return next(w for w in range(300) if (250 - w) == k * (300 - 250))

