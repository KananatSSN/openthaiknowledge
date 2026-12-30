"""ข้อ 1 — Groups of 5: 5 groups of boys and 4 of girls, together 9.

``check`` tries the group sizes; boys is the 25."""
from math import gcd

PARAMS = {'boys': 25}
ANSWER = 9
VARIANTS = [{'boys': 30}]


def solve(boys=25):
    return (boys + 20) // gcd(boys, 20)


def check(boys=25):
    return min(boys // k + 20 // k for k in range(1, 21) if boys % k == 0 and 20 % k == 0)

