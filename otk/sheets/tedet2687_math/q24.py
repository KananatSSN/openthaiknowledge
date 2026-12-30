"""ข้อ 24 — 10 without a group and 8 · 3 from the groups.

``check`` lets the groups form one by one; n is the number of dancers."""
PARAMS = {'n': 210}
ANSWER = 34
VARIANTS = [{'n': 235}]


def solve(n=210):
    return n % 25 + n // 25 * (25 - 22)


def check(n=210):
    out, left = 0, n
    while left >= 25:
        left -= 25
        out += 25 - 22
    return out + left

