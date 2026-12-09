"""ข้อ 19 — 256 players, each loser out at once: 255 matches, one court each at 100 baht, 25,500 baht (option 2).

The answer is the cost. ``check`` plays the rounds out (byes when a round is odd).
"""

PARAMS = {"n": 256, "cost": 100}
ANSWER = 25500
VARIANTS = [{"n": 100}, {"n": 2}, {"n": 1000, "cost": 50}]
NOTE = ("The stem says both 'พบกันหมด' (round robin) and 'ผู้ที่แพ้จะถูกคัดออกทันที' (knockout); the options fit a knockout, as the "
        "transcriber read it (a round robin would cost 3,264,000 baht).")


def solve(n=256, cost=100):
    return (n - 1) * cost


def check(n=256, cost=100):
    matches = 0
    while n > 1:
        matches += n // 2
        n = n // 2 + n % 2
    return matches * cost
