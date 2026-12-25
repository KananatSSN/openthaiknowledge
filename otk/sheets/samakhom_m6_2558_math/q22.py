"""ข้อ 22 — there are 1 + 5 + 15 + 35 + 70 = 126 such numbers up to 5 digits; then 100004, 100013, 100022, 100031.

``s`` is the digit sum 5 and ``k`` the 130. ``solve`` builds the digits by counting; ``check`` counts up."""
from math import comb

PARAMS = {'s': 5, 'k': 130}
ANSWER = 100031
VARIANTS = [{'k': 20}, {'s': 3, 'k': 50}, {'s': 8, 'k': 300}]


def solve(s, k):
    ways = lambda left, places: comb(left + places - 1, places - 1) if places else int(left == 0)
    d = 1
    while k > comb(s - 1 + d - 1, d - 1):
        k -= comb(s - 1 + d - 1, d - 1)
        d += 1
    out = 0
    for i in range(d):
        c = 1 if i == 0 else 0
        while k > ways(s - c, d - i - 1):
            k -= ways(s - c, d - i - 1)
            c += 1
        out, s = 10 * out + c, s - c
    return out


def check(s, k):
    n = 0
    while k:
        n += 1
        k -= sum(map(int, str(n))) == s
    return n
