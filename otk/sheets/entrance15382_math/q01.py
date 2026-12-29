"""ข้อ 1 — the counting numbers up to 100 that 12 divides: 8.

``check`` tests every whole number from −100 to 100."""
PARAMS = {'top': 100, 'b': 4}
ANSWER = 8
VARIANTS = [{'top': 150}, {'b': 5}]


def solve(top=100, b=4):
    return top // (3 * b)


def check(top=100, b=4):
    return sum(x > 0 and x % 3 == 0 and x % b == 0 for x in range(-top, top + 1))
