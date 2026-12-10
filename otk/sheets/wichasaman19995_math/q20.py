"""ข้อ 20 — the three-digit numbers leaving 4 on division by 5 run 104, 109, …, 999: 180 terms summing to
180 · (104 + 999)/2 = 99,270.

The answer is the sum. ``check`` adds them one by one."""

PARAMS = {'lo': 100, 'hi': 999, 'm': 5, 'r': 4}
ANSWER = 99270
VARIANTS = [{'r': 0}, {'m': 7, 'r': 3}, {'lo': 10, 'hi': 99, 'm': 4, 'r': 1}]


def solve(lo=100, hi=999, m=5, r=4):
    first = lo + (r - lo) % m
    last = hi - (hi - r) % m
    n = (last - first) // m + 1
    return n * (first + last) // 2


def check(lo=100, hi=999, m=5, r=4):
    return sum(n for n in range(lo, hi + 1) if n % m == r)
