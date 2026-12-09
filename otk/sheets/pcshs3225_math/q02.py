"""ข้อ 1.2 — 75·500 + 18·20 + 21·10 = 38070 baht: at most 380 hundred-baht notes.

The answer is the number of notes. ``check`` exchanges note by note."""

PARAMS = {'money': ((500, 75), (20, 18), (10, 21)), 'note': 100}
ANSWER = 380
VARIANTS = [{'note': 50}, {'money': ((500, 10), (20, 18), (10, 21))}, {'note': 1000}]


def solve(money=((500, 75), (20, 18), (10, 21)), note=100):
    return sum(v * n for v, n in money) // note


def check(money=((500, 75), (20, 18), (10, 21)), note=100):
    total = sum(v * n for v, n in money)
    k = 0
    while total >= note:
        total -= note
        k += 1
    return k
