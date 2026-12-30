"""ข้อ 10 — The numbers are the ordered sums of 5: 2⁴ = 16.

``check`` tests all numbers up to five digits; s is the 5."""
PARAMS = {'s': 5}
ANSWER = 16
VARIANTS = [{'s': 4}]


def solve(s=5):
    return 2 ** (s - 1)


def check(s=5):
    return sum('0' not in str(n) and sum(map(int, str(n))) == s for n in range(1, 10 ** s))
