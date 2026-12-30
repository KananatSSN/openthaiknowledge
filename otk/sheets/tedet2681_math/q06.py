"""ข้อ 6 — 6 cm by 10 cm.

``check`` halves the longer side four times; s is the size of J0."""
PARAMS = {'s': (24, 40)}
ANSWER = 32
VARIANTS = [{'s': (32, 40)}]


def solve(s=(24, 40)):
    return 2 * (s[0] // 4 + s[1] // 4)


def check(s=(24, 40)):
    a, b = s
    for _ in range(4):
        a, b = min(a, b), max(a, b)
        b //= 2
    return a + b + a + b

