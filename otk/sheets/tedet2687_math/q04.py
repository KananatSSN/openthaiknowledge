"""ข้อ 4 — The factor is 80.

``check`` tries the factors; r is the 48,000."""
PARAMS = {'r': 48000}
ANSWER = 640
VARIANTS = [{'r': 54000}]


def solve(r=48000):
    return 8 * (r // 600)


def check(r=48000):
    factor = next(f for f in range(1, r) if 600 * f == r)
    return sum([factor] * 8)

