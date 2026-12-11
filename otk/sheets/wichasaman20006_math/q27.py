"""ข้อ 27 — mod 5, 4 ≡ −1 and 9 ≡ −1, both raised to odd powers: −1 − 1 ≡ 3.

``check`` builds the whole integer and divides."""

PARAMS = {'a': 4, 'e': 999, 'b': 9, 'f': 555, 'm': 5}
ANSWER = 3
VARIANTS = [{'f': 556}, {'m': 7}, {'a': 2, 'e': 100, 'b': 3, 'f': 50}]


def solve(a=4, e=999, b=9, f=555, m=5):
    return (pow(a, e, m) + pow(b, f, m)) % m


def check(a=4, e=999, b=9, f=555, m=5):
    return (a ** e + b ** f) % m
