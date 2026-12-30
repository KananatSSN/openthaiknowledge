"""ข้อ 7 — The second numbers are 1 − 2ⁿ, and 16 belongs to n = 8: 1 − 256 = −255.

``check`` goes on by the rule 2a − 1; first is the 16."""
PARAMS = {'first': 16}
ANSWER = -255
VARIANTS = [{'first': 14}]


def solve(first=16):
    return 1 - 2 ** (first // 2)


def check(first=16):
    x, a = 2, -1
    while x < first:
        x, a = x + 2, 2 * a - 1
    return a

