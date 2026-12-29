"""ข้อ 8 — C = −2B and A = 2B − C = 4B, so AC + 8B² = 0.

``check`` searches small coefficients."""
PARAMS = {'k': 8, 'b': 1}
ANSWER = 0
VARIANTS = [{'k': 9}]


def solve(k=8, b=1):
    return 4 * b * -2 * b + k * b * b


def check(k=8, b=1):
    # product of roots C/A = 2(−B/A)
    hits = [(a, 2 * b - a) for a in range(-50, 51) if a and 2 * b - a == -2 * b]
    assert len(hits) == 1
    a, c = hits[0]
    return a * c + k * b * b
