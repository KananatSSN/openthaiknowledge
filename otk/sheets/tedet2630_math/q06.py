"""ข้อ 6 — Four of the six results are 13.

``check`` compares the parts instead of the results; s is the 13."""
PARAMS = {'s': 13}
ANSWER = 4
VARIANTS = [{'s': 12}]


def solve(s=13):
    return (9 - 3 + 7, 16 - (5 - 2), 3 + 9 + 1, 19 - (5 + 2), 24 - 6 - 5, 7 + (11 - 6)).count(s)


def check(s=13):
    return sum((9 + 7 == s + 3, 16 + 2 == s + 5, 3 + 9 == s - 1, 19 == s + 5 + 2, 24 == s + 6 + 5, 7 + 11 == s + 6))

