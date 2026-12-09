"""ข้อ 2.9 — B − A = 2⁷ − 2¹ = 126 (the middle powers cancel).

The answer is B − A. ``check`` adds both sums."""

PARAMS = {'lo': 1, 'hi': 6, 'shift': 1}
ANSWER = 126
VARIANTS = [{'hi': 10}, {'shift': 2}, {'lo': 3, 'hi': 8}]


def solve(lo=1, hi=6, shift=1):
    return sum(2 ** (hi + k) for k in range(1, shift + 1)) - sum(2 ** (lo + k) for k in range(shift))


def check(lo=1, hi=6, shift=1):
    return sum(2 ** n for n in range(lo + shift, hi + shift + 1)) - sum(2 ** n for n in range(lo, hi + 1))
