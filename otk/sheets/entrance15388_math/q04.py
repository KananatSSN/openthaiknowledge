"""ข้อ 4 — all three: 180 − 160 = 20; only the first: 95 − 52 − 43 + 20.

``check`` tries the number who like all three."""
PARAMS = {'n': 180}
ANSWER = 20
VARIANTS = [{'n': 178}, {'n': 185}]


def solve(n=180):
    return 95 - 52 - 43 + n - (95 + 92 + 125 - 52 - 43 - 57)


def check(n=180):
    for t in range(44):
        parts = (52 - t, 43 - t, 57 - t, 95 - 52 - 43 + t, 92 - 52 - 57 + t, 125 - 43 - 57 + t, t)
        if min(parts) >= 0 and sum(parts) == n:
            return parts[3]
