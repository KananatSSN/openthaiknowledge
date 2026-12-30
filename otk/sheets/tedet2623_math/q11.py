"""ข้อ 11 — Between 496 and 505 only 500 ends in 0.

``check`` looks for the smallest last digit; n is the 25 cards of 1."""
PARAMS = {'n': 25}
ANSWER = 500
VARIANTS = [{'n': 20}]


def solve(n=25):
    second = 4 * 100 + 8 * 10 + n
    return min(range(497, second), key=lambda v: v % 10)


def check(n=25):
    for d in range(10):
        hit = [v for v in range(497, 480 + n) if str(v).endswith(str(d))]
        if hit:
            return hit[0] if len(hit) == 1 else None
    return None

