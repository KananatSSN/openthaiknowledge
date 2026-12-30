"""ข้อ 16 — The large circle has the radius 3 · 3 = 9, so the slant height is 9 − 6 = 3: 3 · (2 + 3) · 3.

``check`` takes the ring on the floor and divides it by the turns; n is the 3 turns."""
PARAMS = {'n': 3}
ANSWER = 45
VARIANTS = [{'n': 4}]


def solve(n=3):
    return 3 * (2 + 3) * (3 * n - 2 * n)


def check(n=3):
    ring = 3 * ((3 * n) ** 2 - (2 * n) ** 2)
    return ring / n

