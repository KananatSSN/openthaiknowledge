"""ข้อ 23 — 19 deals use 190 cards; the last 10 go to C, the last person of the round: 73 − 57.

``check`` deals step by step; n is the 200 cards."""
from math import isqrt

PARAMS = {'n': 200}
ANSWER = 16
VARIANTS = [{'n': 100}]


def solve(n=200):
    k = (isqrt(8 * n + 1) - 1) // 2
    got = [sum(range(j, k + 1, 3)) for j in (1, 2, 3)]
    got[2] += n - k * (k + 1) // 2
    return max(got) - min(got)


def check(n=200):
    got, card = {'A': 0, 'B': 0, 'C': 0}, 1
    while n:
        for who in 'ABC':
            if n < card:
                got['C'] += n
                n = 0
                break
            got[who] += card
            n -= card
            card += 1
    return max(got.values()) - min(got.values())

