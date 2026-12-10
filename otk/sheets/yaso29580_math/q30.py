"""ข้อ 2.2 — 10t + 5f = 420 gives f = 84 − 2t and t + f = 84 − t; 60 < 84 − t < 70 gives 14 < t < 24, at most 23 tens.

The answer is the most ten-baht coins for total T and coin count strictly between lo and hi. ``check`` tries every t."""

PARAMS = {'T': 420, 'lo': 60, 'hi': 70}
ANSWER = 23
VARIANTS = [{'T': 500}, {'lo': 55}, {'T': 380, 'lo': 50, 'hi': 65}]


def solve(T=420, lo=60, hi=70):
    n5 = T // 5                           # 2t + f = n5 ; count = n5 - t
    return n5 - lo - 1


def check(T=420, lo=60, hi=70):
    best = None
    for t in range(0, T // 10 + 1):
        if (T - 10 * t) % 5 == 0:
            f = (T - 10 * t) // 5
            if lo < t + f < hi:
                best = t
    return best
