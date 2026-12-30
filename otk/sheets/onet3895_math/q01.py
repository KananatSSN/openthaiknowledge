"""ข้อ 1 — 2170 + 274200 + 63900 = 340270.

``check`` adds the parts step by step; b is the 100158."""
PARAMS = {'b': 100158}
ANSWER = 340270
VARIANTS = [{'b': 100148}]


def solve(b=100158):
    return (101243 - b) * 2 + 321 * 200 + 210000 + 639 * 100


def check(b=100158):
    s = 210000
    for _ in range(200):
        s += 321
    for _ in range(300):
        s += 213
    return s + 101243 - b + 101243 - b

