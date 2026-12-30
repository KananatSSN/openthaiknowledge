"""ข้อ 12 — Every coin is turned an odd number of times, so 5r ≥ 12 and 5r is even: r = 4.

``check`` follows the number of tails round by round; k is the 5."""
PARAMS = {'k': 5}
ANSWER = 4
VARIANTS = [{'k': 6}]


def solve(k=5):
    r = 1
    while k * r < 12 or (k * r - 12) % 2 or 12 * (r - (r % 2 == 0)) < k * r:
        r += 1
    return r


def check(k=5):
    seen, r = {0}, 0
    while 12 not in seen:
        # turning x tails back and k − x heads over
        seen = {t - x + (k - x) for t in seen for x in range(k + 1) if x <= t and k - x <= 12 - t}
        r += 1
    return r

