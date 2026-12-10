"""ข้อ 2 — 2 × 19 × 288 = 10944 ≡ 4 (mod 5), so its cube is ≡ 64 ≡ 4 and adding 3 leaves 2.

The answer is the remainder. ``check`` computes the whole number."""

PARAMS = {'f': (2, 19, 288), 'add': 3, 'm': 5}
ANSWER = 2
VARIANTS = [{'add': 4}, {'m': 7}, {'f': (3, 19, 288)}]


def solve(f=(2, 19, 288), add=3, m=5):
    r = 1
    for x in f:
        r = r * (x % m) % m
    return (r ** 3 + add) % m


def check(f=(2, 19, 288), add=3, m=5):
    return (f[0] ** 3 * f[1] ** 3 * f[2] ** 3 + add) % m
