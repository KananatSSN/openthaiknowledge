"""ข้อ 2 — four positive integers whose sums of three are 102, 130, 112, 115: the four together are 459/3 = 153, so they are 51, 23, 41, 38 and
the largest is 51.

The answer is the largest number. ``solve`` subtracts each sum from the total; ``check`` searches a ≤ b and fixes c and d from the smallest and largest sums.
"""

PARAMS = {"sums": (102, 130, 112, 115)}
ANSWER = 51
VARIANTS = [{"sums": (6, 7, 8, 9)}, {"sums": (30, 33, 36, 39)}, {"sums": (101, 103, 112, 115)}]


def solve(sums=(102, 130, 112, 115)):
    if sum(sums) % 3:
        return None
    total = sum(sums) // 3
    nums = [total - s for s in sums]
    return max(nums) if min(nums) > 0 else None


def check(sums=(102, 130, 112, 115)):
    lo, hi = min(sums), max(sums)                 # a + b + c leaves out the largest, b + c + d the smallest
    for a in range(1, lo):
        for b in range(a, lo):
            c = lo - a - b
            d = hi - b - c
            if c >= b and d >= c and sorted([a + b + c, a + b + d, a + c + d, b + c + d]) == sorted(sums):
                return d
    return None
