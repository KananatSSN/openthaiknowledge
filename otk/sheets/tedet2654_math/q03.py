"""ข้อ 3 — The middle is 255, so 510 − 204.

``check`` completes the square for every A; c is the 204."""
PARAMS = {'c': 204}
ANSWER = 306
VARIANTS = [{'c': 153}]


def solve(c=204):
    middle = (51 + 459) // 2
    return 2 * middle - c


def check(c=204):
    total = 3 * (51 + 459) // 2
    for a in range(1, total):
        top, last = total - 51 - a, total - 459 - c
        left, right, middle = total - top - c, total - a - last, total - 51 - 459
        if left + middle + right == total and top + middle + last == total and a + middle + c == total:
            return a
    return None

