"""ข้อ 6 — 5 6/10 = (5 × 10 + 6)/10 = 56/10 (option 4).

The answer is the improper fraction (w·b + a, b), with the same denominator. ``check`` adds b/b for each whole."""

PARAMS = {'w': 5, 'a': 6, 'b': 10}
ANSWER = (56, 10)
VARIANTS = [{'w': 3}, {'a': 7}, {'w': 2, 'a': 3, 'b': 8}]


def solve(w=5, a=6, b=10):
    return (w * b + a, b)


def check(w=5, a=6, b=10):
    top = a
    for _ in range(w):
        top += b
    return (top, b)
