"""ข้อ 6 — 69 = 30 + 27 + 41 − 19 − 7 − 8 + n.

``check`` tries n and adds the seven regions."""
PARAMS = {'all': 69}
ANSWER = 5
VARIANTS = [{'all': 68}, {'all': 70}]


def solve(all=69):
    return all - (30 + 27 + 41 - 19 - 7 - 8)


def check(all=69):
    for n in range(8):
        pairs = 19 - n, 7 - n, 8 - n
        ones = 30 - pairs[0] - pairs[2] - n, 27 - pairs[0] - pairs[1] - n, 41 - pairs[1] - pairs[2] - n
        if min(pairs + ones) >= 0 and sum(pairs + ones) + n == all:
            return n
