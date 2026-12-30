"""ข้อ 14 — 1000 + 500 + 100, 1000 + 6 · 100, 3 · 500 + 100, 2 · 500 + 6 · 100.

``check`` builds the amount note by note; a is the amount."""
PARAMS = {'a': 1600}
ANSWER = 4
VARIANTS = [{'a': 2100}]


def solve(a=1600):
    return sum(1000 * x + 500 * y + 100 * z == a for x in range(7) for y in range(7) for z in range(7))


def check(a=1600):
    ways = {0: 1}
    for note in (100, 500, 1000):
        new = {}
        for total, n in ways.items():
            for k in range(7):
                new[total + k * note] = new.get(total + k * note, 0) + n
        ways = new
    return ways[a]

