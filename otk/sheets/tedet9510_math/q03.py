"""ข้อ 3 — 1,426, then 2,962.

``check`` puts all payments together; s is the balance of day 10."""
PARAMS = {'s': 3352}
ANSWER = 841
VARIANTS = [{'s': 3252}]


def solve(s=3352):
    for x in (-1926, 1536, -2121):
        s += x
    return s


def check(s=3352):
    return s + 1536 - (1926 + 2121)

