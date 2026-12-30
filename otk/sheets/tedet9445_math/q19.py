"""ข้อ 19 — 906 for A, 678 for B and 816 for C.

``check`` counts the votes of men and women; n is the 2400."""
PARAMS = {'n': 2400}
ANSWER = 228
VARIANTS = [{'n': 2000}]


def solve(n=2400):
    return n * (55 * 5 + 45 * 15) // 10000


def check(n=2400):
    men, women = n * 55 // 100, n * 45 // 100
    v = [men * a / 100 + women * b / 100 for a, b in ((40, 35), (35, 20), (25, 45))]
    return round(max(v) - min(v), 9)

