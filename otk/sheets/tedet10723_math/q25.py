"""ข้อ 25 — 360/n must be a whole number with n ≥ 3: 24 − 2.

``check`` tests the polygons; f is the full turn of 360°."""
PARAMS = {'f': 360}
ANSWER = 22
VARIANTS = [{'f': 400}]


def solve(f=360):
    return sum(f % n == 0 for n in range(3, f + 1))


def check(f=360):
    return sum((f // 2 * (n - 2)) % n == 0 for n in range(3, 2 * f))

