"""ข้อ 2.2 — multiples of 6 from 498 to 552 inclusive: 6 × 83 to 6 × 92, ten numbers.

The answer is the count, ends included. ``check`` tests every number."""

PARAMS = {'lo': 498, 'hi': 552}
ANSWER = 10
VARIANTS = [{'hi': 600}, {'lo': 500}, {'lo': 100, 'hi': 200}]
NOTE = "'ระหว่าง 498 ถึง 552' is read as including both ends (8 otherwise)."


def solve(lo=498, hi=552):
    return hi // 6 - (lo - 1) // 6


def check(lo=498, hi=552):
    return sum(1 for n in range(lo, hi + 1) if n % 2 == 0 and n % 3 == 0)
