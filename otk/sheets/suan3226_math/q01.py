"""ข้อ 1 — multiples of 8 from 50 to 150 are 56, 64, …, 144: 12 numbers.

The answer is the count (8 read as a factor, i.e. multiples of 8). ``check`` tests each number."""

PARAMS = {'lo': 50, 'hi': 150, 'k': 8}
ANSWER = 12
VARIANTS = [{'k': 7}, {'hi': 200}, {'lo': 1, 'hi': 100, 'k': 9}]


def solve(lo=50, hi=150, k=8):
    return hi // k - (lo - 1) // k


def check(lo=50, hi=150, k=8):
    return sum(1 for n in range(lo, hi + 1) if n % k == 0)
