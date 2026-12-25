"""ข้อ 36 — four pairs round the table: 3!·2⁴ = 96.

There are ``pairs`` pairs and ``single`` other people. ``check`` lists the seatings."""
from itertools import permutations
from math import factorial

PARAMS = {'pairs': 4, 'single': 0}
ANSWER = 96
VARIANTS = [{'pairs': 2}, {'pairs': 3}, {'pairs': 3, 'single': 1}]


def solve(pairs, single):
    return factorial(pairs + single - 1) * 2 ** pairs


def check(pairs, single):
    n = 2 * pairs + single
    count = 0
    for p in permutations(range(1, n)):                   # person 0 on chair 0; 2k and 2k + 1 are a pair
        chair = {0: 0} | {who: k for k, who in enumerate(p, 1)}
        count += all((chair[2 * k] - chair[2 * k + 1]) % n in (1, n - 1) for k in range(pairs))
    return count
