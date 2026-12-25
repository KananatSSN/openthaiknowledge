"""ข้อ 50 — 56·7 = 392 leaves 24 = 7·3 + 3 (7·2 + 10 is too big), so 7 + 3 + 3 = 13. a = 6 leaves 80, more than 72.

416 is ``n``. ``check`` tries all digits."""
PARAMS = {'n': 416}
ANSWER = 13
VARIANTS = [{'n': 143}, {'n': 300}, {'n': 200}]


def solve(n):
    fits = []
    for a in range(1, 10):
        rest = n - 56 * a
        for b in range(max(1, -(-(rest - 9) // 7)), min(9, (rest - 1) // 7) + 1):
            fits.append(a + b + rest - 7 * b)
    return fits[0] if len(fits) == 1 else None


def check(n):
    R = range(1, 10)
    out = [a + b + c for a in R for b in R for c in R if 56 * a + 7 * b + c == n]
    return out[0] if len(out) == 1 else None
