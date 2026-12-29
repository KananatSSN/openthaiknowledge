"""ข้อ 7 — 5 first digits (not 0), 6 middle ones and 0 or 5 at the end.

``check`` goes through the numbers from 100 to 999."""
PARAMS = {'top': 5}
ANSWER = 60
VARIANTS = [{'top': 6}, {'top': 4}]


def solve(top=5):
    return top * (top + 1) * (2 if top >= 5 else 1)


def check(top=5):
    return sum(n % 5 == 0 and all(int(d) <= top for d in str(n)) for n in range(100, 1000))
