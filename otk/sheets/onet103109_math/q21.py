"""ข้อ 21 — The numbers are 18 and 2: the difference is 16. The answer is the option number.

``check`` searches the numbers; r is the 9."""
PARAMS = {'r': 9}
ANSWER = 1
VARIANTS = [{'r': 19}]


def solve(r=9):
    b = 20 // (r + 1)
    a = 20 - b
    good = [k for k, ok in enumerate((a - b == 16, a * b == 18, a % 2 + b % 2 > 0, a > 18), 1) if ok]
    return good[0] if len(good) == 1 else tuple(good)


def check(r=9):
    a, b = next((a, 20 - a) for a in range(10, 20) if a == r * (20 - a))
    good = [k for k, ok in enumerate((abs(a - b) == 16, a * b == 18, any(v % 2 for v in (a, b)), max(a, b) > 18), 1) if ok]
    return good[0] if len(good) == 1 else tuple(good)

