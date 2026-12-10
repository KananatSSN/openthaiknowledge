"""ข้อ 29 — the odd numbers 17 to 89 are 37 terms averaging 53: 1961.

The answer is the sum. ``check`` adds them."""

PARAMS = {'lo': 17, 'hi': 89}
ANSWER = 1961
VARIANTS = [{'hi': 99}, {'lo': 1}, {'lo': 21, 'hi': 41}]


def solve(lo=17, hi=89):
    n = (hi - lo) // 2 + 1
    return n * (lo + hi) // 2


def check(lo=17, hi=89):
    return sum(range(lo, hi + 1, 2))
