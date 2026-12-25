"""ข้อ 28 — f(3) = 0 needs 3a² − 12 = 0 and 3b² − 27 ≠ 0: a = ±2, b ≠ ±3. |a − b| < 3 leaves b = 0, 1, 2, 4 for a = 2 and four more for a = −2: 8.

3 on the right of B is ``w``. ``check`` tries all pairs."""
PARAMS = {'w': 3}
ANSWER = 8
VARIANTS = [{'w': 2}, {'w': 1}, {'w': 6}]


def solve(w):
    # 2w − 1 values of b around a = 2; 3 is 1 away and −3 is 5 away
    return 2 * (2 * w - 1 - (w > 1) - (w > 5))


def check(w):
    R = range(-40, 41)
    return sum((a - b) ** 2 < w * w and 3 ** 5 + b * b * 3 - 270 != 0 and 3 ** 4 - 2 * 9 + a * a * 3 - 75 == 0 for a in R for b in R)
