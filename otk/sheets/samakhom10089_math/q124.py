"""ข้อ 124 — f(1) = 0, f′(1) = 4, f(2) = 5, f′(2) = 7 give x³ − 3x² + 7x − 5, and A − B + C − D = −f(−1) = 16.

``check`` searches whole coefficients; s is the slope of the second line, which still passes through (2, 5)."""
PARAMS = {'s': 7}
ANSWER = 16
VARIANTS = [{'s': 8}]


def solve(s=7):
    # f = 4(x − 1) + (x − 1)²(1 + k(x − 2)), f′(2) = 4 + 2 + k = s
    k = s - 6
    return 8 - 4 * (1 - 3 * k)


def check(s=7):
    found = []
    for a in range(-6, 7):
        for b in range(-30, 31):
            c = 4 - 3 * a - 2 * b
            d = -a - b - c
            if a and 8 * a + 4 * b + 2 * c + d == 5 and 12 * a + 4 * b + c == s:
                found.append(a - b + c - d)
    assert len(found) == 1
    return found[0]
