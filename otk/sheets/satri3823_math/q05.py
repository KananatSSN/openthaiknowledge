"""ข้อ 5 — 16000 + 1000 + 900 + 250 = 18150 baht: 181 hundred-baht notes.

The answer is the notes. ``check`` exchanges note by note."""

PARAMS = {'money': ((500, 32), (50, 20), (20, 45), (10, 25)), 'note': 100}
ANSWER = 181
VARIANTS = [{'note': 500}, {'money': ((500, 32), (50, 21), (20, 45), (10, 25))}, {'note': 1000}]


def solve(money=((500, 32), (50, 20), (20, 45), (10, 25)), note=100):
    return sum(v * n for v, n in money) // note


def check(money=((500, 32), (50, 20), (20, 45), (10, 25)), note=100):
    total = sum(v * n for v, n in money)
    k = 0
    while total >= note:
        total -= note
        k += 1
    return k
