"""ข้อ 23 — u·v = 0 gives a = −6; (u + v) × w = (12 − 7c, 7b − 16, 3b − 4c) gives b = 5, c = −1: |−35 + 60| = 25.

``check`` tries the integers."""
PARAMS = {'k': 10}                              # |7bc − ka|
ANSWER = 25
VARIANTS = [{'k': 5}]


def solve(k=10):
    a, b, c = -(2 + 10) / 2, (19 + 16) / 7, (12 - 19) / 7
    assert 3 * b - 4 * c == 19
    return abs(7 * b * c - k * a)


def check(k=10):
    out = set()
    r = range(-12, 13)
    for a in r:
        if 2 * a + 2 + 10 != 0:
            continue
        p, q, s = 2 + a, -1 - 2, 5 + 2
        for b in r:
            for c in r:
                if (q * -4 - s * c, s * b - p * -4, p * c - q * b) == (19, 19, 19):
                    out.add(abs(7 * b * c - k * a))
    assert len(out) == 1
    return out.pop()
