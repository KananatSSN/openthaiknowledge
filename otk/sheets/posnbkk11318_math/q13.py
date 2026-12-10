"""ข้อ 13 — the first digit is in place 1, so the other digit is in places 3–6 (4 ways); 5·4·3·2 = 120 letter orders and 10·10 digit
choices: 4·120·100 = 48000.

The answer is the count for L = 6 places, 4 letters from v vowels and 2 digits. ``check`` places the digits and counts."""

PARAMS = {'v': 5, 'digits': 10}
ANSWER = 48000
VARIANTS = [{'v': 6}, {'digits': 8}, {'v': 4, 'digits': 2}]


def solve(v=5, digits=10):
    return 4 * v * (v - 1) * (v - 2) * (v - 3) * digits * digits


def check(v=5, digits=10):
    from itertools import combinations
    from math import perm
    ways = sum(1 for pos in combinations(range(6), 2) if 0 in pos and pos[1] - pos[0] > 1)
    return ways * perm(v, 4) * digits ** 2
