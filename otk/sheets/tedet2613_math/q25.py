"""ข้อ 25 — 6 + 15 − 15.

``check`` finds the rules from the examples; s is the number in the square."""
PARAMS = {'s': 8}
ANSWER = 6
VARIANTS = [{'s': 9}]


def solve(s=8):
    return (4 + 2) + (2 * s - 1) - (2 * 7 + 1)


def check(s=8):
    def rule(known, x):
        # the straight rule through the first two examples, tested on the third
        (a, u), (b, v), (c, w) = known
        m = (v - u) // (b - a)
        assert u + m * (c - a) == w
        return u + m * (x - a)
    return rule(((2, 4), (5, 7), (7, 9)), 4) + rule(((3, 5), (4, 7), (5, 9)), s) - rule(((1, 3), (2, 5), (3, 7)), 7)

