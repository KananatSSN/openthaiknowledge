"""ข้อ 19 — n − 10 < 24, so n is at most 33.

``check`` goes up from 10; r is the 24."""
PARAMS = {'r': 24}
ANSWER = 33
VARIANTS = [{'r': 30}]


def solve(r=24):
    return r + 9


def check(r=24):
    return max(n for n in range(10, 200) if n - 10 < r)

