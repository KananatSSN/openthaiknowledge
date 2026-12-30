"""ข้อ 4 — 5, 6 and 7.

``check`` compares digit by digit; u is the first number after the 3 in millions."""
PARAMS = {'u': 456}
ANSWER = 18
VARIANTS = [{'u': 556}]


def solve(u=456):
    low = 3 * 10 ** 9 + u * 10 ** 6 + 842076
    return sum(d for d in range(10) if low < 3017894625 + d * 10 ** 8 < 3809999726)


def check(u=456):
    total = 0
    for d in range(10):
        block = 100 * d + 17
        if u < block < 809:
            total += d
    return total

