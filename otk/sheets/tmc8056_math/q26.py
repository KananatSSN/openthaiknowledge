"""ข้อ 26 — The number is xyyx with y = 2x + 1; 2 · 4994 − 9944 = 44 for x = 4.

``check`` tests all four-digit palindromes; d is the 44."""
PARAMS = {'d': 44}
ANSWER = 4994
VARIANTS = [{'d': -187}]


def solve(d=44):
    # 2(1001x + 110y) − (1100y + 11x) = 1991x − 880y with y = 2x + 1
    x = (d + 880) // (1991 - 1760)
    return 1001 * x + 110 * (2 * x + 1)


def check(d=44):
    found = []
    for n in range(1000, 10000):
        s = str(n)
        if s == s[::-1] and int(s[2]) == 2 * int(s[3]) + 1 and int(s[1:] + s[0]) == 2 * n - d:
            found.append(n)
    assert len(found) == 1
    return found[0]
