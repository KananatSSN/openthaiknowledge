"""ข้อ 18 — 3t(20 − 2t)/2 is largest halfway between 0 and 10.

``check`` scans the hundredths of a second; v is the 2 cm per second."""
PARAMS = {'v': 2}
ANSWER = 5
VARIANTS = [{'v': 2.5}]


def solve(v=2):
    return 20 / v / 2


def check(v=2):
    return max(range(0, 667), key=lambda t: (20 - v * t / 100) * 3 * t) / 100

