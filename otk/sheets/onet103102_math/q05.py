"""ข้อ 5 — y = 36, and 2 · 36 is not 18. The answer is the option number.

``check`` finds y and puts it in; s is the 18."""
PARAMS = {'s': 18}
ANSWER = 1
VARIANTS = [{'s': 0}]


def solve(s=18):
    return 1 if s else None


def check(s=18):
    y = next(k for k in range(1000) if k - k / 2 == s)
    ok = (2 * y == s, y / 2 == s, 0.5 * y == s, y // 2 == s)
    return next((k for k, w in enumerate(ok, 1) if not w), None)

