"""ข้อ 2 — More than 5 and fewer than 7.

``check`` goes through the counts; v is the number of oval cards."""
PARAMS = {'v': 5, 's': 7}
ANSWER = 6
VARIANTS = [{'v': 7, 's': 9}]


def solve(v=5, s=7):
    return (v + s) // 2


def check(v=5, s=7):
    fits = [c for c in range(50) if v < c < s]
    return fits[0] if len(fits) == 1 else None

