"""ข้อ 6 — 82 · 15 − 87 · 12.

``check`` counts toy by toy; k is the number of toys kept."""
PARAMS = {'k': 5}
ANSWER = 186
VARIANTS = [{'k': 7}]


def solve(k=5):
    return (87 - k) * 15 - 87 * 12


def check(k=5):
    money = 0
    for n in range(87):
        money += 15 - 12 if n >= k else -12
    return money

