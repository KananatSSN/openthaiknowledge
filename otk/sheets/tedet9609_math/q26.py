"""ข้อ 26 — 80, 110 and 140.

``check`` fills column by column; r lists the sums of the rows."""
from itertools import product

PARAMS = {'r': (90, 70, 50, 30, 50)}
ANSWER = 330
VARIANTS = [{'r': (90, 50, 70, 30, 50)}]


def solve(r=(90, 70, 50, 30, 50)):
    low = (50, 40, 90, 60, 50)
    rows = [[p for p in product((0, 20, 30), repeat=5) if sum(p) == s] for s in r]
    rows[2] = [p for p in rows[2] if p[0] == 20]
    rows[4] = [p for p in rows[4] if p[4] == 30]
    state = {((0,) * 5, 0, 0)}
    for k, choice in enumerate(rows):
        state = {(tuple(a + b for a, b in zip(done, p)), n + p.count(20), d + p[k]) for done, n, d in state for p in choice}
        state = {s for s in state if s[1] <= 4 and all(a <= b for a, b in zip(s[0], low))}
    return sum({d for done, n, d in state if done == low and n == 4})


def check(r=(90, 70, 50, 30, 50)):
    found = set()


    def fill(k, left, n, d, down):
        if k == 25:
            if n == 4 and not any(left) and not any(down):
                found.add(d)
            return
        y, x = divmod(k, 5)
        for v in (20,) if k == 10 else (30,) if k == 24 else (0, 20, 30):
            if v > left[y] or v > down[x] or (x == 4 and v != left[y]) or (y == 4 and v != down[x]) or n + (v == 20) > 4:
                continue
            fill(k + 1, [t - v * (i == y) for i, t in enumerate(left)], n + (v == 20), d + v * (x == y), [t - v * (i == x) for i, t in enumerate(down)])


    fill(0, list(r), 0, 0, [50, 40, 90, 60, 50])
    return sum(found)

