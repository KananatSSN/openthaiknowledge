"""ข้อ 22 — |4 − |x − 2|| ≤ 3 means 1 ≤ |x − 2| ≤ 7: x in [−5, 1] or [3, 9]. The integers add to −14 + 42 = 28.

The answer is the sum. ``solve`` adds the two runs; ``check`` tests each integer."""

PARAMS = {'c': 2, 'a': 4, 'b': 3}
ANSWER = 28
VARIANTS = [{'c': 0}, {'b': 2}, {'a': 6, 'b': 2}]


def solve(c=2, a=4, b=3):
    lo, hi = max(a - b, 0), a + b
    xs = set(range(c - hi, c - lo + 1)) | set(range(c + lo, c + hi + 1))
    return sum(xs)


def check(c=2, a=4, b=3):
    return sum(x for x in range(-100, 101) if abs(a - abs(x - c)) <= b)
