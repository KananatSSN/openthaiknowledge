"""ข้อ 17 — The terms are 3n + 1, so the 18th is 55, not 54. The answer is the option number.

``check`` writes the terms; t is the 54."""
PARAMS = {'t': 54}
ANSWER = 1
VARIANTS = [{'t': 55}]


def solve(t=54):
    return 1 if t != 3 * 18 + 1 else None


def check(t=54):
    a = [4]
    while len(a) < 20:
        a.append(a[-1] + 3)
    ok = (a[17] == t, a[14] == 46, a[18] - a[16] == 6, a[9] + a[10] == 65)
    return next((k for k, v in enumerate(ok, 1) if not v), None)

