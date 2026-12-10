"""ข้อ 27 — 12 − □ > 5 needs □ < 7: the digits 0 to 6, seven of them.

The answer is how many digits d make a − d > b. ``check`` tests each digit."""

PARAMS = {'a': 12, 'b': 5}
ANSWER = 7
VARIANTS = [{'b': 8}, {'a': 10}, {'a': 15, 'b': 9}]


def solve(a=12, b=5):
    return len([d for d in range(10) if d < a - b])


def check(a=12, b=5):
    k = 0
    for d in range(10):
        if a - d > b:
            k += 1
    return k
