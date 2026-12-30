"""ข้อ 19 — At least 315 pupils: 972 − 945.

``check`` rounds every possible number; p is the number of pencils."""
PARAMS = {'p': 972}
ANSWER = 27
VARIANTS = [{'p': 1000}]


def solve(p=972):
    return p - 3 * 315


def check(p=972):
    return max(p - 3 * n for n in range(1, 999) if (n + 5) // 10 * 10 == 320)

