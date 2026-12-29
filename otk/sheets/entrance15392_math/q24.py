"""ข้อ 24 — 5(a₁ + 79) = 430 gives a₁ = 7 and d = 8: 7 + 15 + 23 = 45.

``check`` tries the possible first terms."""
PARAMS = {'s': 430}
ANSWER = 45
VARIANTS = [{'s': 475}]


def solve(s=430):
    a = s / 5 - 79
    return 3 * a + 3 * (79 - a) / 9


def check(s=430):
    for d in range(-50, 51):
        t = [79 - d * (9 - k) for k in range(10)]
        if sum(t) == s:
            return sum(t[:3])
