"""ข้อ 18 — b = 4 and 2^(a + 1) = 64.

``check`` searches the exponents; s is the 80."""
PARAMS = {'s': 80}
ANSWER = 9
VARIANTS = [{'s': 48}]


def solve(s=80):
    return (s - 16).bit_length() - 2 + 4


def check(s=80):
    return next(a + b for a in range(20) for b in range(20) if 2 ** (a + 1) + 2 ** b == s and 2 ** (1 + b) == 32)

