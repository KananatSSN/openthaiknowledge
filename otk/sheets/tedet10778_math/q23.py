"""ข้อ 23 — The six stops 2, −5, 7, 4, −1, 3 add up to 10.

``check`` lets the frog jump; n is the 202 jumps."""
PARAMS = {'n': 202}
ANSWER = 337
VARIANTS = [{'n': 100}]


def solve(n=202):
    loop = (2, -5, 7, 4, -1, 3)
    k, r = divmod(n + 1, 6)
    return k * sum(loop) + sum(loop[:r])


def check(n=202):
    ring = (3, -1, 2, 7, -5, 4)                  # clockwise
    p = ring.index(2)
    total = ring[p]
    for _ in range(n):
        p = (p + 2) % 6 if ring[p] > 0 else (p - 1) % 6
        total += ring[p]
    return total

