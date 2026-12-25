"""ข้อ 30 — the ten digits add to 45. With H + I + J = 15 the other seven add to 30: 9 + 7 + 5 + 3 = 24 and 4 + 2 + 0 = 6. The digits left
are 8, 6, 1, so C + F + I = 5 + 2 + 6 = 13.

The printed list of different digits leaves out E; the solver takes all ten to be different, which the key needs (otherwise
15 is also possible). ``total`` is the 15. ``check`` tries every choice."""
from itertools import combinations

PARAMS = {'total': 15}
ANSWER = 13
VARIANTS = [{'total': 9}, {'total': 23}, {'total': 11}]


def solve(total):
    # 4A − 12 for the odd block and 3E − 6 for the even one
    pairs = [(A, E) for A in (9, 7) for E in (8, 6, 4) if 45 - (4 * A - 12) - (3 * E - 6) == total]
    (A, E), = pairs
    left = sorted(set(range(10)) - {A, A - 2, A - 4, A - 6, E, E - 2, E - 4})
    return A - 4 + E - 2 + left[1]


def check(total):
    found = set()
    for A in range(10):
        for E in range(10):
            for low, mid, high in combinations(range(10), 3):
                code = (A, A - 2, A - 4, A - 6, E, E - 2, E - 4, high, mid, low)
                if A % 2 and E % 2 == 0 and min(code) >= 0 and len(set(code)) == 10 and high + mid + low == total:
                    found.add(code[2] + code[5] + mid)
    return found.pop() if len(found) == 1 else None
