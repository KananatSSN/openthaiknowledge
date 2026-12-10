"""ข้อ 28 — 5 children × 4 + 6 left = 26 oranges; 5 each uses 25, leaving 1.

The answer is (kids × a + left) − kids × b. ``check`` deals the oranges again."""

PARAMS = {'kids': 5, 'a': 4, 'left': 6, 'b': 5}
ANSWER = 1
VARIANTS = [{'left': 8}, {'kids': 4}, {'kids': 3, 'a': 2, 'left': 7, 'b': 4}]


def solve(kids=5, a=4, left=6, b=5):
    return kids * a + left - kids * b


def check(kids=5, a=4, left=6, b=5):
    total = 0
    for _ in range(kids):
        total += a
    total += left
    for _ in range(kids):
        total -= b
    return total
