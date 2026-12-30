"""ข้อ 10 — k children with at least 18 and the others with at least 1: 18k + 7 − k ≤ 108, so k ≤ 101/17 and k = 5.

``check`` gives the sweets out one by one; n is the 108."""
PARAMS = {'n': 108}
ANSWER = 5
VARIANTS = [{'n': 90}]


def solve(n=108):
    return min(7, (n - 7) // 17)


def check(n=108):
    have, rest = [1] * 7, n - 7
    for i in range(7):                                          # fill one child after another up to 18
        while rest and have[i] < 18:
            have[i], rest = have[i] + 1, rest - 1
    return sum(v > 17 for v in have)

