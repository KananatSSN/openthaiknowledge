"""ข้อ 10 — The first two statements are true and the third is false (a = 0 and 4): 10 − 5 + 10.

``check`` tests the statements with numbers; p is the loss of 5 points."""
PARAMS = {'p': 5}
ANSWER = 15
VARIANTS = [{'p': 3}]


def solve(p=5):
    return 20 - p


def check(p=5):
    rng = range(-40, 41)
    one = all(1 - a + a == 1 for a in rng)
    two = all(min(range(-90, 91), key=lambda x: abs((x / 2) + a / 2 - a / 2)) == 0 for a in rng)
    three = sum(a * a - 4 * a == 0 for a in rng) == 1
    return sum(10 if t == said else -p for t, said in ((one, True), (two, False), (three, False)))

