"""ข้อ 39 — b runs over 2n + 1, …, 3n and each b allows a = b + 1, …, 2b, that is b values: n(5n + 1)/2 = 164 gives n = 8.

``total`` is the 164. ``check`` counts the pairs for each n."""
PARAMS = {'total': 164}
ANSWER = 8
VARIANTS = [{'total': 11}, {'total': 65}, {'total': 255}]


def solve(total):
    return next(n for n in range(1, 1000) if n * (5 * n + 1) == 2 * total)


def check(total):
    for n in range(1, 13):
        pairs = sum(n <= a and b < a <= 2 * b and 2 * n < b <= 3 * n for a in range(1, 6 * n + 1) for b in range(1, 3 * n + 1))
        if pairs == total:
            return n
    return None
