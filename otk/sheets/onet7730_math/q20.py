"""ข้อ 20 — The sum is 12 · 19 = 228, so A = 8; 38 − 5 = 33.

``check`` tries the leaf A; m is the 19."""
PARAMS = {'m': 19}
ANSWER = 33
VARIANTS = [{'m': 18.75}]


def solve(m=19):
    return 30 + round(12 * m) - 220 - 5


def check(m=19):
    for a in range(2, 10):
        v = [5, 7, 11, 12, 14, 15, 20, 21, 23, 30, 32, 30 + a]
        if sum(v) / len(v) == m:
            return max(v) - min(v)
