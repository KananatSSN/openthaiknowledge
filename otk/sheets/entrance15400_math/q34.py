"""ข้อ 34 — (5000 + x)(75 − 0.01x) is greatest at x = 1250.

``check`` tries every whole number of barrels."""
PARAMS = {'drop': 0.01}
ANSWER = 6250
VARIANTS = [{'drop': 0.012}]


def solve(drop=0.01):
    return 5000 + (75 - 5000 * drop) / (2 * drop)


def check(drop=0.01):
    return max(range(5000, 10001), key=lambda n: n * (75 - drop * (n - 5000)))
