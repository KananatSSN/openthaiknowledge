"""ข้อ 2 — 200 · 11…1 − 11…1 = 2211…1089 with n − 3 ones.

``check`` multiplies the whole number; n is the number of ones."""
PARAMS = {'n': 199}
ANSWER = 217
VARIANTS = [{'n': 50}]


def solve(n=199):
    return 2 + 2 + (n - 3) + 0 + 8 + 9


def check(n=199):
    return sum(int(d) for d in str(199 * int('1' * n)))

