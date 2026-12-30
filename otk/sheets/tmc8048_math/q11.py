"""ข้อ 11 — The numbers of ways are 12, 9, 7, 6 and 15 for a prime sum, which is the largest.

``check`` lists the throws; large = True counts only the primes above 5 in the last event."""
from itertools import product

PARAMS = {'large': False}
ANSWER = 'จ'
VARIANTS = [{'large': True}]


def solve(large=False):
    # with primes above 5 only (7 and 11) there are 8 ways, and the first event has 12
    counts = (12, 9, 7, 6, 8 if large else 15)
    return 'กขคงจ'[counts.index(max(counts))]


def check(large=False):
    sums = [a + b for a, b in product(range(1, 7), repeat=2)]
    primes = {7, 11} if large else {2, 3, 5, 7, 11}
    counts = [sum(s % d == 0 for s in sums) for d in (3, 4, 5, 6)] + [sum(s in primes for s in sums)]
    return ', '.join(k for k, c in zip('กขคงจ', counts) if c == max(counts))
