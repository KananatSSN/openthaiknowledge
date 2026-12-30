"""ข้อ 30 — The candidates are −7, −6, 2 and 3; −7 always works, and 3 fails only for k > 21.

``check`` tests the integers; m is the 7 before x²."""
PARAMS = {'m': 7}
ANSWER = 22
VARIANTS = [{'m': 5}]


def solve(m=7):
    # (mx - k)(x + 7) >= 0; the positive candidates need k > mx
    top = max(x for x in range(1, 40) if 0 <= (x + 2) ** 2 - 11 < 25)
    return m * top + 1


def check(m=7):
    def fits(k):
        return [x for x in range(-60, 60) if 0 <= (x + 2) ** 2 - 11 < 25 and m * x * x + (7 * m - k) * x - 7 * k >= 0]
    return next((k for k in range(-300, 300) if len(fits(k)) == 1), None)
