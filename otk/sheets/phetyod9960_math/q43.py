"""ข้อ 43 — p = 1 + 10⁵ + 10¹⁰ + 10¹⁵ + 10²⁰ has four gaps of 4 zeros: 16.

``check`` divides."""
PARAMS = {'k': 25}
ANSWER = 16
VARIANTS = [{'k': 20}]


def solve(k=25):
    return (k // 5 - 1) * 4


def check(k=25):
    q, r = divmod(int('7' * k), 77777)
    assert r == 0
    return str(q).count('0')
