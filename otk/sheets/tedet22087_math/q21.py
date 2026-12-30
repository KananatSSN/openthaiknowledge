"""ข้อ 21 — (480 + 960) ÷ 4.

``check`` divides the sums first; s is the 160."""
PARAMS = {'s': 160}
ANSWER = 360
VARIANTS = [{'s': 200}]


def solve(s=160):
    return (3 * s + 4 * 240) // 4


def check(s=160):
    a_b = next(x for x in range(9999) if x % 3 == 0 and x // 3 == s)
    return a_b / 4 + 240

