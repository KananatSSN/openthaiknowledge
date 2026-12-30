"""ข้อ 28 — All three make 70, so the smallest is 70 − 52 = 18.

``check`` tries the numbers; s is the 52."""
PARAMS = {'s': 52}
ANSWER = 18
VARIANTS = [{'s': 56}]


def solve(s=52):
    return (40 + 48 + s) // 2 - s


def check(s=52):
    return next(a for a in range(1, 40) for b in (40 - a,) for c in (48 - a,) if a <= b and b + c == s)

