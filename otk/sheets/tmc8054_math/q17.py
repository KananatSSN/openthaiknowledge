"""ข้อ 17 — The k-th group of four is k, k + 2, k + 4, k + 6 with the sum 4k + 12: for 20 groups 840 + 240 = 1080.

``check`` writes the terms down; n is the 80."""
PARAMS = {'n': 80}
ANSWER = 1080
VARIANTS = [{'n': 40}]


def solve(n=80):
    g = n // 4
    return 2 * g * (g + 1) + 12 * g


def check(n=80):
    terms = [1, 3, 5, 7]
    while len(terms) < n:
        terms.append(terms[-4] + 1)
    return sum(terms[:n])

