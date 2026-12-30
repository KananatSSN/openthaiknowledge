"""ข้อ 6 — A child pays 2 · 190 − 345 = 35, a grown-up 120.

``check`` searches the prices; s is the 345."""
PARAMS = {'s': 345}
ANSWER = 155
VARIANTS = [{'s': 340}]


def solve(s=345):
    c = 2 * 190 - s
    return 190 - 2 * c + c


def check(s=345):
    return next(a + c for a in range(1, 191) for c in range(1, 96) if 2 * a + 3 * c == s and a + 2 * c == 190)

